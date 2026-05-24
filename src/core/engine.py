"""
Market Research Engine — analyzes markets, competitors, and audiences.
"""
import os
import json
import asyncio
import aiohttp
from typing import Optional

MIMO_API_URL = "https://api.xiaomi.com/v1/chat/completions"
MIMO_MODEL = "MiMo-V2.5"


class MarketResearchEngine:
    """AI-powered market research engine."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "")

    async def _call_mimo(self, prompt: str) -> str:
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": MIMO_MODEL,
            "messages": [
                {"role": "system", "content": "You are a senior market research analyst. Provide data-driven, actionable insights with specific numbers and evidence."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.5,
            "max_tokens": 3000,
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(MIMO_API_URL, json=payload, headers=headers) as resp:
                data = await resp.json()
                return data["choices"][0]["message"]["content"]

    async def analyze_market(self, product: str, industry: str) -> dict:
        prompt = (
            f"Analyze the market for: {product}\nIndustry: {industry}\n\n"
            f"Provide:\n1. Market Size (TAM, SAM, SOM with estimates)\n"
            f"2. Growth Rate and Projections\n3. Key Market Drivers\n4. Market Trends\n"
            f"5. Barriers to Entry\n6. Opportunities\n\n"
            f"Format as JSON with keys: market_size (tam, sam, som, currency), growth_rate, "
            f"drivers (array), trends (array), barriers (array), opportunities (array)"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"analysis": result}

    async def analyze_competitors(self, product: str, industry: str) -> dict:
        prompt = (
            f"Analyze competitors for: {product}\nIndustry: {industry}\n\n"
            f"Provide top 5-8 competitors with: name, description, strengths, weaknesses, market_share, pricing\n"
            f"Also provide competitive positioning recommendations.\n"
            f"Format as JSON with keys: competitors (array), positioning_strategy, competitive_advantages"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"competitors": [], "strategy": result}

    async def profile_audience(self, product: str, industry: str) -> dict:
        prompt = (
            f"Create target audience profiles for: {product}\nIndustry: {industry}\n\n"
            f"Create 3-4 detailed personas with: name, demographics, psychographics, "
            f"pain_points, goals, buying_behavior, preferred_channels\n"
            f"Format as JSON with key: personas (array)"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"personas": result}

    async def generate_swot(self, product: str, industry: str) -> dict:
        prompt = (
            f"SWOT analysis for {product} in {industry}:\n"
            f"5+ items per category with explanations.\n"
            f"Format as JSON with keys: strengths, weaknesses, opportunities, threats"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"swot": result}

    async def analyze_trends(self, industry: str) -> dict:
        prompt = (
            f"Current and emerging trends in {industry}:\n"
            f"Include: technology trends, consumer behavior, regulatory, economic factors.\n"
            f"Format as JSON with keys: technology, consumer, regulatory, economic (each array)"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"trends": result}

    async def process(self, data: dict) -> dict:
        mode = data.get("mode", "market")
        product = data.get("product", "")
        industry = data.get("industry", "")
        if mode == "market":
            r = await self.analyze_market(product, industry)
        elif mode == "competitors":
            r = await self.analyze_competitors(product, industry)
        elif mode == "audience":
            r = await self.profile_audience(product, industry)
        elif mode == "swot":
            r = await self.generate_swot(product, industry)
        elif mode == "trends":
            r = await self.analyze_trends(industry)
        else:
            return {"error": "Invalid mode", "status": "error"}
        return {**r, "status": "success"}
