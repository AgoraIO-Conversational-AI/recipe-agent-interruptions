"""Maps INTERRUPTION_MODE → the Agora v3 `turn_detection.interruption` config dict.

Kept free of `agora_agent` imports so it is unit-testable without the SDK.
"""
from typing import Any, Dict, Optional

INTERRUPT_KEYWORDS = ["stop", "wait", "hold on"]


def build_interruption_config(mode: Optional[str]) -> Dict[str, Any]:
    mode = (mode or "interruptible").strip().lower()
    if mode == "uninterruptable":
        # The user can't interrupt; speech during a reply is answered afterwards.
        return {"mode": "off", "when_off": "append"}
    if mode == "keywords":
        # Only these phrases interrupt the agent.
        return {"mode": "keywords", "keywords": list(INTERRUPT_KEYWORDS)}
    # Any user speech interrupts the agent.
    return {"mode": "start_of_speech"}
