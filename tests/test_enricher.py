import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from src.ai.enricher import ContentEnricher
from src.ai.prompting.enrichment import GROUNDING_RULES
from src.models import (
    ArtifactSource,
    ClassificationResult,
    ContentAnalysis,
    ContentArtifact,
    ContentBlock,
    ContentItem,
    ProcessingResult,
    SourceType,
)
from src.processing import ProfileRegistry
from src.processing.profiles import LoadedProfile
from src.processing.tools import ToolRegistry, ToolResult


PROFILES = ProfileRegistry.load(
    Path(__file__).resolve().parents[1] / "profiles", "tech-news"
)


def make_item() -> ContentItem:
    return ContentItem(
        id="rss:test:item",
        source_type=SourceType.RSS,
        title="A technical release",
        url="https://example.com/item",
        content="A project released a new architecture.",
        published_at=datetime.now(timezone.utc),
        profile="tech-news",
        processing=ProcessingResult(
            classification=ClassificationResult(
                profile="tech-news", method="source_override"
            ),
            analysis=ContentAnalysis(
                score=8.5,
                reason="Important release",
                summary="A new architecture was released.",
                tags=["systems"],
            ),
        ),
    )


def make_tool_only_profiles() -> ProfileRegistry:
    profile = PROFILES.get("tech-news")
    background = next(
        block for block in profile.definition.enrichment.blocks
        if block.id == "background"
    )
    enrichment = profile.definition.enrichment.model_copy(update={"blocks": [background]})
    definition = profile.definition.model_copy(update={"enrichment": enrichment})
    tool_only_profile = LoadedProfile(
        definition=definition,
        match_prompt=profile.match_prompt,
        analysis_prompt=profile.analysis_prompt,
        enrichment_prompt=profile.enrichment_prompt,
    )
    return ProfileRegistry({profile.id: tool_only_profile}, profile.id)


def queued_ai(responses):
    requests = []
    responses = iter(responses)

    async def complete(**kwargs):
        requests.append(kwargs)
        return next(responses)

    return SimpleNamespace(complete=complete), requests


class RecordingTools:
    names = {"web_search", "history_search"}

    def __init__(self):
        self.calls = []

    async def execute(self, request_id, block_id, tool, arguments, current_item=None):
        self.calls.append((block_id, tool, arguments))
        return ToolResult(request_id, block_id, tool, [])


class FakeTools:
    names = {"web_search", "history_search"}

    async def execute(self, request_id, block_id, tool, arguments, current_item=None):
        assert block_id == "background"
        assert tool == "web_search"
        assert arguments["query"] in {"A technical release", "project architecture"}
        return ToolResult(
            request_id=request_id,
            block_id=block_id,
            tool=tool,
            results=[
                {
                    "title": "Project documentation",
                    "url": "https://docs.example.com/project",
                    "text": "Architecture background.",
                }
            ],
        )


def run_enrichment(*responses, profile="tech-news", language="en"):
    complete = AsyncMock(side_effect=[json.dumps(response) for response in responses])
    item = make_item()
    item.profile = profile
    item.processing.classification.profile = profile
    enricher = ContentEnricher(
        SimpleNamespace(complete=complete), PROFILES, [language], tools=FakeTools(),
    )
    asyncio.run(enricher._enrich_item(item))
    return item.processing.artifacts[language], [call.kwargs for call in complete.await_args_list]


def test_enrichment_generates_blocks_and_validated_sources():
    plan = {"tool_requests": [{
        "block_id": "background", "tool": "web_search",
        "arguments": {"query": "project architecture"}, "purpose": "Explain the existing architecture",
    }]}
    summary = {
        "id": "summary", "title": "摘要",
        "content": "項目發佈了新的架構，它改變了系統設計，並採用了新的邊界。",
    }
    background = {
        "id": "background", "title": "背景", "content": "旧架构的背景信息。",
        "source_refs": ["tool-1"],
    }
    artifact, requests = run_enrichment(
        plan,
        {"title": "新架構發佈", "blocks": [summary]},
        {"title": "新架構發佈", "blocks": [summary, background]},
        language="zh",
    )
    assert artifact.title == "新架构发布"
    assert artifact.blocks[0].content == "项目发布了新的架构，它改变了系统设计，并采用了新的边界。"
    assert [block.id for block in artifact.blocks] == [
        "summary",
        "background",
    ]
    assert artifact.blocks[-1].title == "背景"
    assert artifact.blocks[0].primary is True
    assert artifact.blocks[1].primary is False
    assert artifact.blocks[-1].source_refs == ["tool-1-1"]
    assert artifact.sources[0].url == "https://example.com/item"
    assert artifact.sources[1].url == "https://docs.example.com/project"
    assert len(requests) == 3
    assert "explicitly mentioned in the item" in requests[0]["system"]
    assert "Treat the source item as the primary account" in requests[1]["system"]
    assert "Simplified Chinese (language tag `zh`)" in requests[1]["user"]
    assert requests[2]["user"].startswith(requests[1]["user"])
    assert "https://docs.example.com/project" in requests[1]["user"]
    assert "missing required blocks: background" in requests[2]["user"]


@pytest.mark.parametrize("empty", [False, True])
def test_two_tool_blocks_need_only_one_generation_per_language(empty):
    plan = {"tool_requests": [
        {"block_id": block, "tool": "web_search", "arguments": {"query": block}, "purpose": block}
        for block in ("background", "impact")
    ]}
    entry_bg = {"title": "Evidence 1", "url": "https://example.com/context-1", "text": "External context"}
    entry_impact = {"title": "Evidence 2", "url": "https://example.com/context-2", "text": "Impact context"}
    tools = SimpleNamespace(names=FakeTools.names, execute=AsyncMock(side_effect=[
        ToolResult("tool-1", "background", "web_search", [] if empty else [entry_bg]),
        ToolResult("tool-2", "background", "web_search", [] if empty else [entry_bg]),
        ToolResult("tool-3", "impact", "web_search", [] if empty else [entry_impact]),
    ]))
    artifact = json.dumps({"title": "Release", "blocks": [
        {"id": "impact", "title": "Impact", "content": "Effect", "source_refs": [] if empty else ["tool-3-1"]},
        {"id": "background", "title": "History", "content": "Context", "source_refs": [] if empty else ["tool-1-1"]},
        {"id": "summary", "title": "News", "content": "Release"},
    ]})
    complete = AsyncMock(side_effect=[json.dumps(plan), artifact, artifact])
    item = make_item()
    enricher = ContentEnricher(SimpleNamespace(complete=complete), PROFILES, ["zh", "en"], tools=tools)
    asyncio.run(enricher._enrich_item(item))

    assert tools.execute.await_count == 3
    assert complete.await_count == 3
    planning, zh, en = [call.kwargs for call in complete.await_args_list]
    assert zh["system"] == en["system"]
    assert item.content not in zh["system"] and "External context" not in zh["system"]
    zh_prefix, zh_target = zh["user"].rsplit("\n\n# Target language\n\n", 1)
    en_prefix, en_target = en["user"].rsplit("\n\n# Target language\n\n", 1)
    assert zh_prefix == en_prefix
    assert zh_prefix.startswith(planning["user"])
    assert "Simplified Chinese" in zh_target and "language `en`" in en_target
    for call in complete.await_args_list[1:]:
        user = call.kwargs["user"]
        if empty:
            assert "No tool results are available" in user
        else:
            assert "for block `background` only\n- `tool-1-1`" in user
            assert "for block `impact` only\n- `tool-3-1`" in user
    for language in ("zh", "en"):
        result = item.processing.artifacts[language]
        assert [block.id for block in result.blocks] == ["summary", "background", "impact"]
        assert [s.id for s in result.sources] == (
            ["primary"] if empty else ["primary", "tool-1-1", "tool-3-1"]
        )


@pytest.mark.parametrize("invalid", ["tool-1-1", "tool-1", "tool-99-1"])
def test_combined_generation_rejects_misassigned_citations_after_one_repair(invalid):
    plan = {"tool_requests": [{
        "block_id": "background", "tool": "web_search",
        "arguments": {"query": "project architecture"}, "purpose": "Explain the release",
    }]}
    bad = json.dumps({"title": "Release", "blocks": [
        {"id": "summary", "title": "News", "content": "Release", "source_refs": [invalid]},
        {"id": "background", "title": "Background", "content": "Context"},
    ]})
    complete = AsyncMock(side_effect=[json.dumps(plan), bad, bad])
    item = make_item()
    enricher = ContentEnricher(SimpleNamespace(complete=complete), PROFILES, ["zh"], tools=FakeTools())
    with pytest.raises(ValueError, match="Invalid enrichment artifact"):
        asyncio.run(enricher._enrich_item(item))
    assert "Block summary contains unknown source refs" in complete.await_args.kwargs["user"]
    assert complete.await_count == 3
    assert not item.processing.artifacts


def test_enrichment_rejects_tool_on_unapproved_block():
    response = json.dumps(
        {
            "tool_requests": [
                {
                    "block_id": "summary",
                    "tool": "web_search",
                    "arguments": {"query": "unapproved"},
                    "purpose": "Rewrite the news",
                }
            ]
        }
    )
    ai_client, requests = queued_ai([response, response])

    tools = SimpleNamespace(names=FakeTools.names, execute=AsyncMock())
    enricher = ContentEnricher(
        ai_client,
        PROFILES,
        ["zh"],
        tools=tools,
    )

    with pytest.raises(ValueError, match="Invalid enrichment tool plan") as exc_info:
        asyncio.run(enricher._enrich_item(make_item()))

    assert "not allowed for block summary" in str(exc_info.value.__cause__)
    assert len(requests) == 2
    assert "not allowed for block summary" in requests[1]["user"]
    tools.execute.assert_not_awaited()


@pytest.mark.parametrize("block_id,error", [
    ("summary", "Tool web_search is not allowed for block summary"),
    ("unknown", "Tool request targets unknown block: unknown"),
])
def test_enrichment_repairs_tool_permissions_before_executing(block_id, error):
    allowed_request = {
        "block_id": "background",
        "tool": "web_search",
        "arguments": {"query": "project architecture"},
        "purpose": "Explain the existing architecture",
    }
    complete = AsyncMock(side_effect=[
        json.dumps({"tool_requests": [
            allowed_request,
            {**allowed_request, "block_id": block_id},
        ]}),
        json.dumps({"tool_requests": [allowed_request]}),
    ])
    tools = FakeTools()
    tools.execute = AsyncMock(wraps=tools.execute)
    enricher = ContentEnricher(
        SimpleNamespace(complete=complete), PROFILES, ["zh"], tools=tools,
    )

    results = asyncio.run(enricher._plan_and_execute_tools(make_item(), PROFILES.get("tech-news"), "Item"))

    assert complete.await_count == 2
    assert error in complete.await_args_list[1].kwargs["user"]
    # An invalid plan must not execute even its allowed requests before correction.
    assert tools.execute.await_count == 2
    assert [result.block_id for result in results] == ["background", "background"]


def test_enrichment_repairs_invalid_web_search_query_before_execution():
    responses = iter(
        [
            json.dumps({"tool_requests": [
                {
                    "block_id": "background",
                    "tool": "web_search",
                    "arguments": {"query": "   "},
                    "purpose": "Find project context",
                }
            ]}),
            json.dumps({"tool_requests": []}),
        ]
    )
    ai_client, requests = queued_ai(responses)
    tools = RecordingTools()

    enricher = ContentEnricher(
        ai_client, PROFILES, ["en"], tools=tools
    )

    results = asyncio.run(
        enricher._plan_and_execute_tools(make_item(), PROFILES.get("tech-news"))
    )

    assert len(requests) == 2
    assert "non-empty query" in requests[1]["user"]
    assert tools.calls == []
    assert results == []


def test_enrichment_rejects_malformed_tool_plan():
    async def complete(**kwargs):
        return "[]"

    enricher = ContentEnricher(
        SimpleNamespace(complete=complete),
        PROFILES,
        ["zh"],
        tools=FakeTools(),
    )

    with pytest.raises(ValueError, match="tool plan"):
        asyncio.run(enricher._enrich_item(make_item()))


def test_enrichment_repairs_malformed_tool_plan_once():
    artifact, requests = run_enrichment(
        [],
        {"tool_requests": []},
        {"title": "Technical release", "blocks": [
            {"id": "summary", "title": "Summary", "content": "A complete summary."},
            {"id": "background", "title": "Background", "content": "Context for the release."},
        ]},
    )
    assert len(requests) == 3
    assert all(request["temperature"] == 0 for request in requests)
    assert artifact.blocks[0].id == "summary"
    assert [source.url for source in artifact.sources] == ["https://example.com/item"]


def _artifact_response(invalid_field=None):
    title = "AI release"
    summary_title = "AI update"
    summary_content = "A new version is available."
    if invalid_field == "artifact_title":
        title = "…"
    elif invalid_field == "block_title":
        summary_title = "…"
    elif invalid_field == "block_content":
        summary_content = "..."
    return json.dumps({
        "title": title,
        "blocks": [
            {
                "id": "summary",
                "title": summary_title,
                "content": summary_content,
                "source_refs": [],
            },
            {
                "id": "background",
                "title": "Background",
                "content": "The release changes the system architecture.",
                "source_refs": [],
            },
        ],
    })


@pytest.mark.parametrize(
    ("invalid_field", "persistent"),
    [
        (field, persistent)
        for field in ("artifact_title", "block_title", "block_content")
        for persistent in (False, True)
    ],
)
def test_enrichment_repairs_or_rejects_ellipsis_artifact_fields(
    invalid_field, persistent
):
    ai_client, requests = queued_ai([
        json.dumps({"tool_requests": []}),
        _artifact_response(invalid_field),
        _artifact_response(invalid_field if persistent else None),
    ])
    item = make_item()
    enricher = ContentEnricher(
        ai_client, PROFILES, ["en"], tools=FakeTools()
    )

    if persistent:
        with pytest.raises(ValueError, match="Invalid enrichment artifact"):
            asyncio.run(enricher._enrich_item(item))
    else:
        asyncio.run(enricher._enrich_item(item))

    assert len(requests) == 3
    assert "not satisfy the output contract" in requests[2]["user"]
    assert "only punctuation" in requests[2]["user"]
    if persistent:
        assert "en" not in item.processing.artifacts
    else:
        assert item.processing.artifacts["en"].title == "AI release"


def _tool_only_response(invalid_field=None):
    title = "AI release"
    block_title = "Background"
    block_content = "The earlier system architecture provides useful context."
    if invalid_field == "header_title":
        title = "…"
    elif invalid_field == "block_title":
        block_title = "!!!"
    elif invalid_field == "block_content":
        block_content = "..."
    return json.dumps({
        "title": title,
        "blocks": [
            {
                "id": "background",
                "title": block_title,
                "content": block_content,
                "source_refs": [],
            }
        ],
    })


@pytest.mark.parametrize(
    ("invalid_field", "persistent"),
    [
        (field, persistent)
        for field in ("header_title", "block_title", "block_content")
        for persistent in (False, True)
    ],
)
def test_enrichment_repairs_or_rejects_ellipsis_header_fields(
    invalid_field, persistent
):
    ai_client, requests = queued_ai([
        json.dumps({"tool_requests": [{
            "block_id": "background",
            "tool": "web_search",
            "arguments": {"query": "project architecture"},
            "purpose": "Find project context",
        }]}),
        _tool_only_response(invalid_field),
        _tool_only_response(invalid_field if persistent else None),
    ])
    item = make_item()
    tools = RecordingTools()
    enricher = ContentEnricher(
        ai_client,
        make_tool_only_profiles(),
        ["en"],
        tools=tools,
    )

    if persistent:
        with pytest.raises(ValueError, match="Invalid enrichment artifact"):
            asyncio.run(enricher._enrich_item(item))
    else:
        asyncio.run(enricher._enrich_item(item))

    assert len(requests) == 3
    assert "not satisfy the output contract" in requests[2]["user"]
    assert "only punctuation" in requests[2]["user"]
    assert len(tools.calls) == 2
    if persistent:
        assert "en" not in item.processing.artifacts
    else:
        assert item.processing.artifacts["en"].title == "AI release"
        assert item.processing.artifacts["en"].blocks[0].title == "Background"


@pytest.mark.parametrize("change,error", [
    ({"title": " ", "content": ""}, "cannot be empty"),
    ({"id": "section"}, "unknown blocks: section"),
    ({"id": "solution"}, "duplicate block: solution"),
], ids=["empty-block", "schema-type-as-id", "duplicate-id"])
def test_enrichment_repairs_invalid_blog_block_once(change, error):
    background = {"id": "background", "type": "section", "title": "Background", "content": "Constraints."}
    others = [
        {"id": "solution", "title": "Solution", "content": "Implementation."},
        {"id": "takeaway", "title": "Takeaway", "content": "Limited applicability."},
    ]
    artifact, requests = run_enrichment(
        {"title": "A technical story", "blocks": [{**background, **change}, *others]},
        {"title": "A technical story", "blocks": [background, *others]},
        profile="tech-blog",
    )
    assert len(requests) == 2
    assert requests[1]["temperature"] == 0
    assert "corrected JSON object" in requests[1]["user"]
    assert error in requests[1]["user"]
    assert [block.id for block in artifact.blocks] == ["background", "solution", "takeaway"]
    assert all(not block.primary for block in artifact.blocks)


def test_failed_reenrichment_removes_stale_target_artifact():
    async def complete(**kwargs):
        return json.dumps(
            {
                "title": "A technical story",
                "blocks": [
                    {
                        "id": "story",
                        "type": "section",
                        "title": "",
                        "content": "",
                        "source_refs": [],
                    }
                ],
            }
        )

    item = make_item()
    item.profile = "tech-blog"
    item.processing.classification.profile = "tech-blog"
    item.processing.artifacts["en"] = ContentArtifact(
        language="en",
        title="Stale story",
    )
    enricher = ContentEnricher(
        SimpleNamespace(complete=complete),
        PROFILES,
        ["en"],
        tools=FakeTools(),
    )

    with pytest.raises(ValueError, match="Invalid enrichment artifact"):
        asyncio.run(enricher._enrich_item(item))

    assert "en" not in item.processing.artifacts


def test_enrichment_rejects_cross_block_source_reference():
    block = ContentBlock(
        id="summary",
        type="section",
        title="News",
        content="Content",
        source_refs=["tool-1-1"],
    )
    tool_result = ToolResult(
        request_id="tool-1",
        block_id="background",
        tool="web_search",
        results=[
            {
                "title": "Source",
                "url": "https://example.com/source",
                "text": "Context",
            }
        ],
    )

    with pytest.raises(ValueError, match="unknown source refs"):
        ContentEnricher._validate_blocks(
            [block], PROFILES.get("tech-news"), [tool_result]
        )


def test_enrichment_rejects_empty_required_block():
    block = ContentBlock(
        id="summary",
        type="section",
        title=" ",
        content="",
        source_refs=[],
    )

    with pytest.raises(ValueError, match="cannot be empty"):
        ContentEnricher._validate_blocks(
            [block], PROFILES.get("tech-news"), []
        )


@pytest.mark.parametrize(
    ("title", "content"),
    [("…", "Valid content."), ("Valid title", "!!!")],
)
def test_enrichment_rejects_placeholder_text_in_final_blocks(title, content):
    block = ContentBlock(
        id="background",
        type="section",
        title=title,
        content=content,
        source_refs=[],
    )

    with pytest.raises(ValueError, match="cannot be empty"):
        ContentEnricher._validate_blocks(
            [block], make_tool_only_profiles().get("tech-news"), []
        )


def test_enrichment_accepts_short_chinese_text_in_final_blocks():
    block = ContentBlock(
        id="background",
        type="section",
        title="AI",
        content="新",
        source_refs=[],
    )

    ContentEnricher._validate_blocks(
        [block], make_tool_only_profiles().get("tech-news"), []
    )


def test_enrichment_batch_reports_failure_without_discarding_successes():
    async def complete(**kwargs):
        raise RuntimeError("AI unavailable")

    successful_item = make_item()
    failed_item = make_item().model_copy(update={"id": "rss:test:failed"})
    enricher = ContentEnricher(
        SimpleNamespace(complete=complete),
        PROFILES,
        ["zh"],
        tools=FakeTools(),
    )

    async def enrich_item(item):  # type: ignore[no-untyped-def]
        if item.id == failed_item.id:
            raise RuntimeError("AI unavailable")

    enricher._enrich_item = enrich_item  # type: ignore[method-assign]

    result = asyncio.run(enricher.enrich_batch([successful_item, failed_item]))

    assert result.status == "partial_failure"
    assert result.succeeded_ids == [successful_item.id]
    assert result.failed_ids == [failed_item.id]
    assert result.failures[failed_item.id] == "RuntimeError: AI unavailable"


def test_history_search_reuses_one_call_for_both_languages(tmp_path, monkeypatch):
    (tmp_path / "horizon-2026-04-01-en.md").write_text(
        "### [Atlas preview](https://example.com/preview) ⭐️ 8/10\n\n"
        "Atlas preview requires manual batch configuration.\n\n---\n",
        encoding="utf-8",
    )
    tools = ToolRegistry(tmp_path)
    tool_calls = []
    execute = tools.execute

    async def record_execute(**kwargs):
        tool_calls.append(kwargs)
        return await execute(**kwargs)

    monkeypatch.setattr(tools, "execute", record_execute)
    requests = []

    async def complete(**kwargs):
        requests.append(kwargs)
        if kwargs["system"].startswith("# Tool planning"):
            return json.dumps({"tool_requests": [
                {"block_id": "background", "tool": "history_search",
                 "arguments": {"query": query}, "purpose": "Find the earlier version"}
                for query in ("Atlas preview", "Atlas batch")
            ]})
        assert "history_search for block `background` only" in kwargs["user"]
        assert "Atlas preview requires manual batch configuration." in kwargs["user"]
        return json.dumps({"title": "Atlas release", "blocks": [{
            "id": "summary", "title": "Summary", "content": "Atlas now automates batching.",
        }, {
            "id": "background", "title": "Earlier coverage",
            "content": "The April 1 digest covered the preview's manual batch configuration.",
            "source_refs": ["tool-1-1"],
        }]})

    item = make_item()
    item.published_at = datetime(2026, 4, 2, tzinfo=timezone.utc)
    enricher = ContentEnricher(SimpleNamespace(complete=complete), PROFILES, ["en", "zh"], tools=tools)

    asyncio.run(enricher._enrich_item(item))

    assert len(tool_calls) == 1
    assert tool_calls[0]["current_item"] is item
    # One planning call, then a complete artifact per language.
    assert len(requests) == 3
    for language in ("en", "zh"):
        artifact = item.processing.artifacts[language]
        assert artifact.sources[0].url == str(item.url)
        assert artifact.sources[1].url == "https://example.com/preview"
        assert artifact.sources[1].title.startswith("2026-04-01")
        assert artifact.blocks[-1].source_refs == ["tool-1-1"]


def test_enrichment_searches_claim_first_and_deduplicates_before_limit():
    queries = []

    async def complete(**kwargs):
        return json.dumps({"tool_requests": [
            {"block_id": "background", "tool": "web_search",
             "arguments": {"query": query}, "purpose": "Verify the release"}
            for query in (
                " a TECHNICAL   release ",
                "project architecture",
                " Project  Architecture ",
                "architecture limitations",
                "unneeded fourth query",
            )
        ]})

    class RecordingTools:
        names = {"web_search", "history_search"}

        async def execute(self, request_id, block_id, tool, arguments, current_item=None):
            queries.append(arguments["query"])
            return ToolResult(request_id, block_id, tool, [])

    enricher = ContentEnricher(
        SimpleNamespace(complete=complete), PROFILES, ["en"], tools=RecordingTools()
    )
    asyncio.run(enricher._plan_and_execute_tools(make_item(), PROFILES.get("tech-news")))

    assert queries == [
        "A technical release", "project architecture", "architecture limitations"
    ]


def test_enrichment_keeps_primary_and_all_cited_supporting_sources():
    item = make_item()
    sources = {
        source_id: ArtifactSource(id=source_id, title=source_id, url=url)
        for source_id, url in (
            ("tool-1-1", str(item.url)),
            ("tool-1-2", "https://docs.example.com/release"),
            ("tool-2-1", "https://docs.example.com/release"),
            ("tool-2-2", "https://docs.example.com/limitations"),
            ("tool-2-3", "https://example.com/extra"),
        )
    }
    blocks = [ContentBlock(
        id="background", title="Background", content="Grounded context.",
        source_refs=list(sources),
    )]

    selected = ContentEnricher._select_sources(item, blocks, sources)

    assert [source.url for source in selected] == [
        str(item.url), "https://docs.example.com/release",
        "https://docs.example.com/limitations", "https://example.com/extra",
    ]
    assert blocks[0].source_refs == ["primary", "tool-1-2", "tool-2-2", "tool-2-3"]


def test_enrichment_prompt_requires_numeric_and_source_consistency():
    assert "approved/rejected or detected/missed" in GROUNDING_RULES
    assert "numerical and logical consistency" in GROUNDING_RULES
    assert "Primary Source URL first" in GROUNDING_RULES
    assert "non-overlapping" in GROUNDING_RULES


def test_enrichment_preserves_same_query_evidence_for_separate_blocks():
    async def complete(**kwargs):
        return json.dumps({"tool_requests": [
            {"block_id": block_id, "tool": "web_search",
             "arguments": {"query": "project architecture"},
             "purpose": "Verify this block's facts"}
            for block_id in ("background", "impact")
        ]})

    class RecordingTools:
        names = {"web_search", "history_search"}

        async def execute(self, request_id, block_id, tool, arguments, current_item=None):
            return ToolResult(request_id, block_id, tool, [{
                "title": arguments["query"], "url": "https://docs.example.com/project",
                "text": "Architecture background.",
            }])

    enricher = ContentEnricher(
        SimpleNamespace(complete=complete), PROFILES, ["en"], tools=RecordingTools()
    )
    results = asyncio.run(
        enricher._plan_and_execute_tools(make_item(), PROFILES.get("tech-news"))
    )

    assert [(result.block_id, result.results[0]["title"]) for result in results] == [
        ("background", "A technical release"),
        ("background", "project architecture"),
        ("impact", "project architecture"),
    ]
