"""ScamShield API — minimal FastAPI service.

Same detection rules as the static web demo, exposed as JSON so the
frontend (or a future mini program) can call it.
"""

from __future__ import annotations

import re
from typing import List

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="ScamShield API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)


class PatternMatch(BaseModel):
    id: str
    name: str
    explanation: str
    actions: List[str]
    evidence: List[str]


class AnalyzeResponse(BaseModel):
    score: int
    level: str
    patterns: List[PatternMatch]
    links: List[str]


RULES = [
    {
        "id": "fake-investment",
        "name": "Fake investment / Ponzi scheme",
        "weight": 50,
        "patterns": [
            r"guarantee[ds]?\s+(?:\w+\s+){0,4}(?:return|profit|interest)",
            r"risk[-\s]?free",
            r"\d{1,3}\s*%\s*(?:monthly|per month|a month|annual|yearly)",
            r"(?:monthly|annual)\s+returns?",
            r"稳赚|保本|高额回报|月收益|年化收益|内部消息|原始股",
        ],
        "explanation": (
            "This message promises returns that are too good to be true. "
            "Legitimate investments never guarantee profits or advertise "
            "risk-free high returns — that is the signature of a Ponzi scheme."
        ),
        "actions": [
            "Do not transfer any money.",
            "Do not install apps or share account credentials.",
            "Verify the company with an official financial regulator.",
            "Show this message to a family member before acting.",
        ],
    },
    {
        "id": "phishing",
        "name": "Phishing / fake bank alert",
        "weight": 48,
        "patterns": [
            r"(?:account|card)\s+(?:will be|has been)\s+(?:frozen|suspended|locked)",
            r"verify\s+your\s+(?:identity|account)",
            r"(?:click|tap)\s+(?:the\s+)?link",
            r"(?:账户|银行卡).{0,12}(?:冻结|异常|停用)",
            r"(?:验证|核实).{0,8}(?:身份|账户)",
        ],
        "explanation": (
            "Banks do not ask you to verify your identity through a link in an "
            "SMS or chat. This is a phishing attempt designed to steal your "
            "login details or install malware."
        ),
        "actions": [
            "Do not click the link.",
            "Open your bank's official app or call the number on your card.",
            "Never share passwords, verification codes, or card numbers.",
            "Report and delete the message.",
        ],
    },
    {
        "id": "prize",
        "name": "Prize / shipping-fee scam",
        "weight": 44,
        "patterns": [
            r"you(?:'ve| have)\s+won",
            r"claim\s+(?:your\s+)?(?:prize|gift|reward)",
            r"(?:pay|send)\s+(?:only\s+)?[$¥€£]?\s*\d+(?:\.\d+)?\s*(?:shipping|delivery|fee)",
            r"中奖|恭喜您|领取奖品|支付.{0,6}邮费",
        ],
        "explanation": (
            "You cannot win a prize you never entered. The small shipping fee "
            "is the hook — the real goal is your card details or a recurring "
            "subscription."
        ),
        "actions": [
            "Do not pay any fee to receive a prize.",
            "Do not enter card or bank details.",
            "Check the giveaway on the brand's official website.",
            "Delete the message.",
        ],
    },
    {
        "id": "impersonation",
        "name": "Authority impersonation",
        "weight": 52,
        "patterns": [
            r"(?:this is|call(?:ing)? from)\s+(?:the\s+)?(?:police|prosecutor|court|customs)",
            r"safe\s+account",
            r"涉嫌|洗钱|通缉|安全账户|公检法",
            r"(?:case|warrant)\s+(?:number|no\.)",
        ],
        "explanation": (
            "Real police, prosecutors, and courts never ask you to move money "
            "to a safe account or handle a case over a chat app. This is a "
            "classic authority-impersonation fraud."
        ),
        "actions": [
            "Hang up or stop replying.",
            "Never transfer money to a safe account.",
            "Call the police on an official number you look up yourself.",
            "Tell a family member immediately.",
        ],
    },
]

LINK_RE = re.compile(r"https?://[^\s<>\"']+", re.IGNORECASE)
SUSPICIOUS_TLD_RE = re.compile(
    r"\.(?:xyz|top|click|vip|work|buzz|loan|men|live|info)(?:[/?#:]|$)", re.IGNORECASE
)
SHORTENER_RE = re.compile(
    r"(?:bit\.ly|t\.cn|tinyurl\.com|goo\.gl|ow\.ly|is\.gd|dwz\.cn)", re.IGNORECASE
)
URGENCY_RE = re.compile(
    r"(?:urgent|immediately|within 24 hours|final warning|act now|last chance|"
    r"expires today|冻结|立即|最后通知|马上)",
    re.IGNORECASE,
)


@app.get("/healthz")
def healthz() -> dict:
    return {"ok": True}


@app.post("/api/analyze", response_model=AnalyzeResponse)
def analyze(payload: AnalyzeRequest) -> AnalyzeResponse:
    text = payload.text
    score = 0
    matches: List[PatternMatch] = []

    for rule in RULES:
        evidence = []
        for pattern in rule["patterns"]:
            found = re.search(pattern, text, re.IGNORECASE)
            if found:
                evidence.append(found.group(0))
        if evidence:
            score += rule["weight"] + min(len(evidence) - 1, 2) * 4
            matches.append(
                PatternMatch(
                    id=rule["id"],
                    name=rule["name"],
                    explanation=rule["explanation"],
                    actions=rule["actions"],
                    evidence=evidence,
                )
            )

    links = LINK_RE.findall(text)
    if any(SUSPICIOUS_TLD_RE.search(u) or SHORTENER_RE.search(u) for u in links):
        score += 16

    if URGENCY_RE.search(text):
        score += 10

    score = min(score, 100)
    level = "high" if score >= 55 else "medium" if score >= 25 else "low"
    matches.sort(key=lambda m: next(r["weight"] for r in RULES if r["id"] == m.id), reverse=True)

    return AnalyzeResponse(score=score, level=level, patterns=matches, links=links)
