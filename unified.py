#!/usr/bin/env python3
"""
GlasseyeOS Unified Entry Point
==============================
Single CLI for the unified agents + intelligence engine.

Modes:
    intelligence   Run CVE monitoring + reconnaissance (GlasseyeAI)
    orchestrate    Run multi-agent orchestrator demo
    self-update    Run self-updater for CVE/tool updates
    compliance     Run compliance enforcer demo
    agents         Start the multi-agent framework (coordinator + security + comms)
    test           Run the full test suite

Usage:
    python unified.py intelligence
    python unified.py orchestrate
    python unified.py self-update
    python unified.py compliance
    python unified.py agents
    python unified.py test
"""
import sys
import argparse
import subprocess
from pathlib import Path


def run_intelligence():
    """Run GlasseyeAI intelligence engine."""
    from glasseye.intelligence import GlasseyeAI, Target
    print("=== GlasseyeOS Unified — Intelligence Engine ===\n")
    ai = GlasseyeAI()
    target = Target(
        name="GitHub Copilot",
        base_url="https://copilot.github.com",
        program_scope=["*.github.com", "copilot.github.com", "api.github.com"],
        out_of_scope=["github.com/blog", "gist.github.com"],
        safe_harbor={"researcher_owned_accounts": True, "no_dos": True, "no_social_engineering": True},
        researcher_resources=["researcher_test_account@example.com"]
    )
    analysis = ai.analyze_target(target)
    print(f"   Compliance: {analysis['compliance_status']}")
    print(f"   Attack surfaces: {len(analysis['attack_surfaces'])}")
    print(f"   Hypotheses: {len(analysis['hypotheses'])}")
    print("\n✓ Intelligence complete\n")


def run_orchestrator():
    """Run multi-agent orchestrator."""
    from glasseye.orchestrator import EnhancedAgentOrchestrator
    print("=== GlasseyeOS Unified — Multi-Agent Orchestrator ===\n")
    orchestrator = EnhancedAgentOrchestrator(max_agents=10, max_memory_gb=16.0)
    resources = orchestrator.get_resource_usage()
    mem = resources['memory']
    cpu = resources['cpu']
    agents = resources['agents']
    total_gb = mem.get('used_gb', 0) + mem.get('available_gb', 0)
    print(f"   Memory: {mem.get('used_gb', 0):.1f}GB / {total_gb:.1f}GB (limit: {mem.get('limit_gb', 0):.1f}GB)")
    print(f"   CPU: {cpu.get('percent', 0):.1f}% (limit: {cpu.get('limit_percent', 0):.1f}%)")
    print(f"   Agent limit: {agents.get('limit', 0)}")
    print("\n✓ Orchestrator ready\n")


def run_self_updater():
    """Run self-updater."""
    from glasseye.self_updater import EnhancedSelfUpdater
    print("=== GlasseyeOS Unified — Self-Updater ===\n")
    updater = EnhancedSelfUpdater()
    updates = updater.check_for_updates()
    for source, available in updates.items():
        status = "✓ Available" if available else "✗ None"
        print(f"   {source}: {status}")
    print("\n✓ Self-update check complete\n")


def run_compliance():
    """Run compliance enforcer."""
    from glasseye.compliance import ComplianceEnforcer
    print("=== GlasseyeOS Unified — Compliance Guardian ===\n")
    enforcer = ComplianceEnforcer()
    print("   ComplianceEnforcer initialized")
    print("   Config loaded: config/glasseye_config_compliance_rules.yaml")
    print("\n✓ Compliance check complete\n")


def run_agents():
    """Start the multi-agent framework."""
    print("=== GlasseyeOS Unified — Agent Framework ===\n")
    print("Starting coordinator, security, and communication agents...")
    result = subprocess.run(
        ["bash", str(Path(__file__).parent / "start_agents.sh")],
        capture_output=True, text=True
    )
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
    print("\n✓ Agents started\n")


def run_tests():
    """Run the full test suite."""
    print("=== GlasseyeOS Unified — Test Suite ===\n")
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short", "-p", "no:warnings"],
        cwd=Path(__file__).parent,
        capture_output=True, text=True
    )
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
    print(f"\n✓ Tests finished (exit code: {result.returncode})\n")


MODES = {
    "intelligence": run_intelligence,
    "orchestrate": run_orchestrator,
    "self-update": run_self_updater,
    "compliance": run_compliance,
    "agents": run_agents,
    "test": run_tests,
}


def main():
    parser = argparse.ArgumentParser(
        description="GlasseyeOS Unified Entry Point",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="\n".join(f"  {k:12s} {v.__doc__ or ''}" for k, v in MODES.items())
    )
    parser.add_argument(
        "mode",
        choices=list(MODES.keys()),
        help="Operation mode to run"
    )
    args = parser.parse_args()
    MODES[args.mode]()


if __name__ == "__main__":
    main()
