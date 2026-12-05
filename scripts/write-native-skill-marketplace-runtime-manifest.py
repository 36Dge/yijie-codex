"""FEAT-174 native local marketplace policy, state and refresh adapters."""
import importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("native_skill_market_previous", Path(__file__).with_name("write-document-runtime-manifest.py"))
previous_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous_module)
base = previous_module.base
previous = base.reviewed_patch_files
def reviewed_patches(patch_dir, profile="input-only"):
    patches = [patch_dir / "chat-models" / name for name in (
        "0025-native-skill-marketplace.patch", "0026-deep-search-model-view.patch",
        "0027-scoped-search-progress.patch", "0028-public-message-publication.patch",
        "0029-resume-after-terminal-error.patch", "0030-declared-public-preview.patch",
        "0031-market-turn-admission.patch", "0032-native-market-approval.patch",
        "0033-native-mcp-call-receipt.patch", "0034-scoped-page-fetch.patch",
        "0035-fetch-answer-context.patch", "0036-hosted-search-followup.patch",
        "0037-idle-review-publication.patch",
        "0038-minimax-search-source-titles.patch",
        "0039-empty-assistant-replay.patch",
        "0040-account-mcp-tool-approval.patch",
        "0041-native-full-tool-approval.patch",
        "0042-account-skill-resource-reads.patch",
    )]
    if any(not patch.is_file() or patch.is_symlink() for patch in patches):
        raise SystemExit("Reviewed local Runtime patch unavailable")
    return previous(patch_dir, profile) + patches
base.reviewed_patch_files = reviewed_patches
if __name__ == "__main__":
    raise SystemExit(base.main())
