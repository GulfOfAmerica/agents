#!/usr/bin/env python3
"""Merge GlasseyeOS-AI into agents repo as agents/glasseye/ package."""
import shutil
import os
import re
from pathlib import Path

SRC = Path("/home/x/GlasseyeOS-AI")
DST = Path("/home/x/agents/glasseye")
TEST_DST = Path("/home/x/agents/tests/glasseye")

# Files to copy: (source_name, dest_name)
MODULES = [
    ("glasseye_core.py", "intelligence.py"),
    ("agent_orchestrator.py", "orchestrator.py"),
    ("knowledge_base.py", "knowledge_base.py"),
    ("self_updater.py", "self_updater.py"),
    ("compliance_enforcer.py", "compliance.py"),
    ("campaign_templates.py", "campaigns.py"),
    ("tool_generator.py", "tool_generator.py"),
    ("enhanced_features_part2.py", "features.py"),
]

# Test files to copy
TESTS = [
    ("tests/test_agent_orchestrator.py", "test_orchestrator.py"),
    ("tests/test_all.py", "test_all.py"),
    ("tests/test_compliance_enforcer.py", "test_compliance.py"),
    ("tests/test_enhanced_self_updater.py", "test_self_updater.py"),
    ("tests/test_tool_generator.py", "test_tool_generator.py"),
    ("tests/conftest.py", "conftest.py"),
]

# Data dirs to copy
DATA_DIRS = [
    ("config", "config"),
    ("data_sources", "data_sources"),
    ("templates", "templates"),
    ("skills", "skills"),
    ("generated_tools", "generated_tools"),
]

print("Creating directories...")
DST.mkdir(exist_ok=True)
TEST_DST.mkdir(parents=True, exist_ok=True)

# Copy modules
for src_name, dst_name in MODULES:
    src = SRC / src_name
    dst = DST / dst_name
    if src.exists():
        shutil.copy2(src, dst)
        print(f"  copied {src_name} -> {dst_name}")
    else:
        print(f"  MISSING: {src_name}")

# Copy tests
for src_name, dst_name in TESTS:
    src = SRC / src_name
    dst = TEST_DST / dst_name
    if src.exists():
        shutil.copy2(src, dst)
        print(f"  copied test {src_name} -> {dst_name}")
    else:
        print(f"  MISSING test: {src_name}")

# Copy data dirs
for src_name, dst_name in DATA_DIRS:
    src = SRC / src_name
    dst = DST / dst_name
    if src.exists():
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        print(f"  copied dir {src_name} -> {dst_name}")
    else:
        print(f"  MISSING dir: {src_name}")

# Create __init__.py
init_content = '''"""Glasseye Intelligence Engine — CVE monitoring, self-updater, compliance, knowledge base."""

from .intelligence import GlasseyeAI, Target, AnalysisResult
from .orchestrator import EnhancedAgentOrchestrator, AgentTask, AgentType, AgentResult
from .knowledge_base import KnowledgeBase, CVEEntry, DisclosedBounty, GeneratedTool, Campaign
from .self_updater import EnhancedSelfUpdater
from .compliance import ComplianceEnforcer
from .campaigns import CampaignTemplate
from .tool_generator import ToolGenerator
from .features import EnhancedFeatures

__all__ = [
    "GlasseyeAI", "Target", "AnalysisResult",
    "EnhancedAgentOrchestrator", "AgentTask", "AgentType", "AgentResult",
    "KnowledgeBase", "CVEEntry", "DisclosedBounty", "GeneratedTool", "Campaign",
    "EnhancedSelfUpdater",
    "ComplianceEnforcer",
    "CampaignTemplate",
    "ToolGenerator",
    "EnhancedFeatures",
]
'''
(DST / "__init__.py").write_text(init_content)
print("  created __init__.py")

print("\nFixing imports...")

# Build import map: old_module -> new_module
import_map = {
    "glasseye_core": "glasseye.intelligence",
    "agent_orchestrator": "glasseye.orchestrator",
    "knowledge_base": "glasseye.knowledge_base",
    "self_updater": "glasseye.self_updater",
    "compliance_enforcer": "glasseye.compliance",
    "campaign_templates": "glasseye.campaigns",
    "tool_generator": "glasseye.tool_generator",
    "enhanced_features_part2": "glasseye.features",
    "compliance_rules": "glasseye.config.compliance_rules",  # YAML, not Python
}

# Fix imports in all copied .py files
for pyfile in list(DST.glob("*.py")) + list(TEST_DST.glob("*.py")):
    txt = pyfile.read_text()
    orig = txt
    # Replace "from module_name import" or "import module_name"
    for old_mod, new_mod in import_map.items():
        # Handle: from module_name import X
        txt = re.sub(
            rf'from\s+{re.escape(old_mod)}\s+import',
            f'from {new_mod} import',
            txt
        )
        # Handle: import module_name
        txt = re.sub(
            rf'(?<!\.)\bimport\s+{re.escape(old_mod)}\b(?!\.)',
            f'import {new_mod}',
            txt
        )
        # Handle: module_name.ClassName() or module_name.function()
        txt = re.sub(
            rf'\b{re.escape(old_mod)}\.',
            f'{new_mod.replace(".", "_")}.',  # This is tricky, better to just not use module.function patterns
            txt
        )
    if txt != orig:
        pyfile.write_text(txt)
        print(f"  fixed imports in {pyfile.name}")

print("\nDone. Created agents/glasseye/ package.")
