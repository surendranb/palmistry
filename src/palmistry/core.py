# SPDX-License-Identifier: MIT
"""Structured palmistry geometry & cross-tradition comparison (Western Cheirology vs Samudrika Shastra).

Honest boundary: this package does NOT inspect images directly. A user (or a vision-capable
client LLM) supplies measured/observed landmarks, and this module computes exact element ratios
and cross-tradition structured checklists. Zero medical, lifespan, or fatalistic claims.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

DISCLAIMER = "Educational / traditional symbolic study — never a medical, financial, legal, or lifespan prediction."

MOUNT_MAP = {
    "jupiter": {"western": "Mount of Jupiter (index base)", "samudrika": "Guru Parvata", "theme": "ambition, leadership, teaching"},
    "saturn": {"western": "Mount of Saturn (middle base)", "samudrika": "Shani Parvata", "theme": "discipline, patience, solitude"},
    "apollo": {"western": "Mount of Apollo / Sun (ring base)", "samudrika": "Surya Parvata", "theme": "expression, recognition, craft"},
    "mercury": {"western": "Mount of Mercury (pinky base)", "samudrika": "Budha Parvata", "theme": "communication, trade, analysis"},
    "venus": {"western": "Mount of Venus (thumb pad)", "samudrika": "Shukra Parvata", "theme": "vitality, warmth, aesthetics"},
    "moon": {"western": "Mount of Luna / Moon (lower ulnar edge)", "samudrika": "Chandra Parvata", "theme": "imagination, reflection, travel"},
    "mars": {"western": "Plain / Mounts of Mars", "samudrika": "Mangala Parvata", "theme": "resilience, courage, directness"},
}

LINE_MAP = {
    "heart": {"western": "Heart Line (upper horizontal)", "samudrika": "Hridaya Rekha", "theme": "relational style & emotional pacing"},
    "head": {"western": "Head Line (middle horizontal)", "samudrika": "Mastishka Rekha", "theme": "decision & problem-solving style"},
    "life": {"western": "Life Line (curves around thumb pad)", "samudrika": "Jeevan Rekha", "theme": "energy & adaptability (NOT lifespan)"},
    "fate": {"western": "Fate / Saturn Line (vertical center)", "samudrika": "Bhagya Rekha", "theme": "structure, calling, work trajectory"},
    "sun": {"western": "Sun / Apollo Line (under ring finger)", "samudrika": "Surya Rekha", "theme": "visibility & creative output"},
}


def palm_quick_guide() -> Dict[str, Any]:
    """Zero-input beginner observation checklist (60-second self-study guide)."""
    return {
        "steps": [
            "1. Compare dominant hand (active/present habits) vs non-dominant hand (baseline tendencies).",
            "2. Measure 3 numbers in mm/cm (or ratios): palm width, palm length (wrist crease to middle-finger base), and middle-finger length.",
            "3. Pass those 3 numbers to `classify_hand_element` to compute Earth / Air / Fire / Water objectively.",
            "4. Note 1–2 clear line observations (curved vs straight, joined vs separate Heart/Head) for `analyze_palm_observations`.",
        ],
        "safety_boundary": "This server does not read photos directly and never predicts health, death, or lifespan.",
        "disclaimer": DISCLAIMER,
    }


def classify_hand_element(palm_width: float, palm_length: float, middle_finger_length: float) -> Dict[str, Any]:
    """Classify hand element (Earth/Air/Fire/Water) using deterministic palm & finger ratios."""
    if palm_width <= 0 or palm_length <= 0 or middle_finger_length <= 0:
        raise ValueError("[INPUT_FIXABLE] Measurements must be positive numbers (use consistent units: cm, mm, or inches).")

    palm_ratio = palm_width / palm_length              # ~1.0 = square palm; <0.9 = rectangular/oblong
    finger_ratio = middle_finger_length / palm_length  # >=0.75 = long fingers; <0.75 = short fingers

    is_square = palm_ratio >= 0.90
    is_long_fingers = finger_ratio >= 0.78

    if is_square and not is_long_fingers:
        element, traits = "Earth", "Square palm + shorter fingers (traditionally linked with practical, tactile focus)"
    elif is_square and is_long_fingers:
        element, traits = "Air", "Square palm + longer fingers (traditionally linked with analytical, verbal focus)"
    elif not is_square and not is_long_fingers:
        element, traits = "Fire", "Rectangular palm + shorter fingers (traditionally linked with energetic, action-oriented focus)"
    else:
        element, traits = "Water", "Rectangular palm + longer fingers (traditionally linked with reflective, creative focus)"

    return {
        "element": element,
        "summary": traits,
        "measurements": {"palm_width": palm_width, "palm_length": palm_length, "middle_finger_length": middle_finger_length},
        "ratios": {"palm_width_over_length": round(palm_ratio, 3), "middle_finger_over_palm": round(finger_ratio, 3)},
        "thresholds": {"square_palm": "width/length >= 0.90", "long_fingers": "finger/palm >= 0.78"},
        "disclaimer": DISCLAIMER,
    }


def finger_ratio_analysis(index_length: float, ring_length: float, middle_length: float, pinky_length: float) -> Dict[str, Any]:
    """Compute relative finger ratios (2D:4D, Mercury/Apollo balance) with clear framing."""
    vals = (index_length, ring_length, middle_length, pinky_length)
    if any(v <= 0 for v in vals):
        raise ValueError("[INPUT_FIXABLE] All finger lengths must be positive numbers in matching units.")
    ratio_2d_4d = index_length / ring_length
    pinky_vs_ring = pinky_length / ring_length
    return {
        "index_over_ring_2d_4d": round(ratio_2d_4d, 3),
        "index_vs_ring": "longer index (Jupiter-dominant)" if ratio_2d_4d > 1.015 else ("longer ring (Apollo-dominant)" if ratio_2d_4d < 0.985 else "nearly balanced"),
        "pinky_over_ring": round(pinky_vs_ring, 3),
        "index_over_middle": round(index_length / middle_length, 3),
        "note": "Traditional symbolic ratio descriptors; 2D:4D is not a diagnostic metric.",
        "disclaimer": DISCLAIMER,
    }


def analyze_palm_observations(
    lines: Optional[List[str]] = None,
    mounts: Optional[List[str]] = None,
    dominant_hand: str = "right",
) -> Dict[str, Any]:
    """Map observed lines/mounts side-by-side across Western Cheirology and Samudrika Shastra."""
    l_keys = [x.strip().lower() for x in (lines or list(LINE_MAP.keys())) if x.strip()]
    m_keys = [x.strip().lower() for x in (mounts or []) if x.strip()]
    unknown = [k for k in l_keys if k not in LINE_MAP] + [k for k in m_keys if k not in MOUNT_MAP]

    matched_lines = [LINE_MAP[k] for k in l_keys if k in LINE_MAP]
    matched_mounts = [MOUNT_MAP[k] for k in m_keys if k in MOUNT_MAP]
    return {
        "dominant_hand": dominant_hand,
        "hand_note": "Western modern study treats dominant hand as present expression & non-dominant as baseline; Samudrika Shastra notes historical gendered conventions that modern learners typically replace with active/passive hands.",
        "lines": matched_lines,
        "mounts": matched_mounts,
        "unknown_keys": unknown,
        "disclaimer": DISCLAIMER,
    }
