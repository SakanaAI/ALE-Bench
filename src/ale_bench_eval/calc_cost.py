from decimal import Decimal

from genai_prices import Usage, calc_price
from genai_prices.types import ModelPrice, Tier, TieredPrices
from pydantic_ai.usage import RunUsage

FALLBACK_DICT = {
    "gpt-6.3-astra": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(8), tiers=[Tier(start=272000, price=Decimal(16))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(4) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(8) / Decimal(10))]
        ),
        cache_write_mtok=TieredPrices(base=Decimal(10), tiers=[Tier(start=272000, price=Decimal(20))]),
        output_mtok=TieredPrices(base=Decimal(40), tiers=[Tier(start=272000, price=Decimal(60))]),
    ),
    "gpt-6.2-astra": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(8), tiers=[Tier(start=272000, price=Decimal(16))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(4) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(8) / Decimal(10))]
        ),
        cache_write_mtok=TieredPrices(base=Decimal(10), tiers=[Tier(start=272000, price=Decimal(20))]),
        output_mtok=TieredPrices(base=Decimal(40), tiers=[Tier(start=272000, price=Decimal(60))]),
    ),
    "gpt-6.2-sol": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(2), tiers=[Tier(start=272000, price=Decimal(4))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(1) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(2) / Decimal(10))]
        ),
        cache_write_mtok=TieredPrices(base=Decimal(25) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(5))]),
        output_mtok=TieredPrices(base=Decimal(10), tiers=[Tier(start=272000, price=Decimal(15))]),
    ),
    "gpt-6.1-terra": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(1), tiers=[Tier(start=272000, price=Decimal(2))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(5) / Decimal(100), tiers=[Tier(start=272000, price=Decimal(1) / Decimal(10))]
        ),
        cache_write_mtok=TieredPrices(
            base=Decimal(125) / Decimal(100), tiers=[Tier(start=272000, price=Decimal(25) / Decimal(10))]
        ),
        output_mtok=TieredPrices(base=Decimal(5), tiers=[Tier(start=272000, price=Decimal(75) / Decimal(10))]),
    ),
    "gpt-6.1-sol": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(2), tiers=[Tier(start=272000, price=Decimal(4))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(2) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(4) / Decimal(10))]
        ),
        cache_write_mtok=TieredPrices(base=Decimal(25) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(5))]),
        output_mtok=TieredPrices(base=Decimal(10), tiers=[Tier(start=272000, price=Decimal(15))]),
    ),
    "gpt-6-sol": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(2), tiers=[Tier(start=272000, price=Decimal(4))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(2) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(4) / Decimal(10))]
        ),
        cache_write_mtok=TieredPrices(base=Decimal(25) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(5))]),
        output_mtok=TieredPrices(base=Decimal(10), tiers=[Tier(start=272000, price=Decimal(15))]),
    ),
    "gpt-6-luna": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(1) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(2) / Decimal(10))]
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(1) / Decimal(100), tiers=[Tier(start=272000, price=Decimal(2) / Decimal(100))]
        ),
        cache_write_mtok=TieredPrices(
            base=Decimal(125) / Decimal(1000), tiers=[Tier(start=272000, price=Decimal(25) / Decimal(100))]
        ),
        output_mtok=TieredPrices(
            base=Decimal(5) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(75) / Decimal(100))]
        ),
    ),
    "gpt-6-astra": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(10), tiers=[Tier(start=272000, price=Decimal(20))]),
        cache_read_mtok=TieredPrices(base=Decimal(1), tiers=[Tier(start=272000, price=Decimal(2))]),
        cache_write_mtok=TieredPrices(base=Decimal(125) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(25))]),
        output_mtok=TieredPrices(base=Decimal(50), tiers=[Tier(start=272000, price=Decimal(75))]),
    ),
    "gpt-5.6-sol": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(5), tiers=[Tier(start=272000, price=Decimal(10))]),
        cache_read_mtok=TieredPrices(base=Decimal(5) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(1))]),
        cache_write_mtok=TieredPrices(
            base=Decimal(625) / Decimal(100), tiers=[Tier(start=272000, price=Decimal(125) / Decimal(10))]
        ),
        output_mtok=TieredPrices(base=Decimal(30), tiers=[Tier(start=272000, price=Decimal(45))]),
    ),
    "gpt-5.6-terra": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(25) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(5))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(25) / Decimal(100), tiers=[Tier(start=272000, price=Decimal(5) / Decimal(10))]
        ),
        cache_write_mtok=TieredPrices(
            base=Decimal(3125) / Decimal(1000), tiers=[Tier(start=272000, price=Decimal(625) / Decimal(100))]
        ),
        output_mtok=TieredPrices(base=Decimal(15), tiers=[Tier(start=272000, price=Decimal(225) / Decimal(10))]),
    ),
    "gpt-5.6-luna": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(1), tiers=[Tier(start=272000, price=Decimal(2))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(1) / Decimal(10), tiers=[Tier(start=272000, price=Decimal(2) / Decimal(10))]
        ),
        cache_write_mtok=TieredPrices(
            base=Decimal(125) / Decimal(100), tiers=[Tier(start=272000, price=Decimal(25) / Decimal(10))]
        ),
        output_mtok=TieredPrices(base=Decimal(6), tiers=[Tier(start=272000, price=Decimal(9))]),
    ),
    "gpt-5.5-2026-04-23": ModelPrice(
        input_mtok=Decimal(5),
        cache_read_mtok=Decimal(5) / Decimal(10),
        output_mtok=Decimal(30),
    ),
    "gpt-5.4-nano-2026-03-17": ModelPrice(
        input_mtok=Decimal(2) / Decimal(10),
        cache_read_mtok=Decimal(2) / Decimal(100),
        output_mtok=Decimal(125) / Decimal(100),
    ),
    "gpt-5.4-mini-2026-03-17": ModelPrice(
        input_mtok=Decimal(75) / Decimal(100),
        cache_read_mtok=Decimal(75) / Decimal(1000),
        output_mtok=Decimal(45) / Decimal(10),
    ),
    "gpt-5.4-2026-03-05": ModelPrice(
        input_mtok=Decimal(25) / Decimal(10),
        cache_read_mtok=Decimal(25) / Decimal(100),
        output_mtok=Decimal(15),
    ),
    "gpt-5.3-codex": ModelPrice(
        input_mtok=Decimal(175) / Decimal(100),
        cache_read_mtok=Decimal(175) / Decimal(1000),
        output_mtok=Decimal(14),
    ),
    "gpt-5.2-2025-12-11": ModelPrice(
        input_mtok=Decimal(175) / Decimal(100),
        cache_read_mtok=Decimal(175) / Decimal(1000),
        output_mtok=Decimal(14),
    ),
    "gpt-5.2-codex": ModelPrice(
        input_mtok=Decimal(175) / Decimal(100),
        cache_read_mtok=Decimal(175) / Decimal(1000),
        output_mtok=Decimal(14),
    ),
    "gpt-5.1-codex-max": ModelPrice(
        input_mtok=Decimal(125) / Decimal(100),
        cache_read_mtok=Decimal(125) / Decimal(1000),
        output_mtok=Decimal(10),
    ),
    "gemini-helium": ModelPrice(
        input_mtok=Decimal(15) / Decimal(10),
        cache_read_mtok=Decimal(75) / Decimal(1000),
        output_mtok=Decimal(75) / Decimal(10),
    ),
    "gemini-4-neon": ModelPrice(
        input_mtok=Decimal(3),
        cache_read_mtok=Decimal(15) / Decimal(100),
        output_mtok=Decimal(15),
    ),
    "gemini-4-hydrogen": ModelPrice(
        input_mtok=Decimal(15) / Decimal(10),
        cache_read_mtok=Decimal(75) / Decimal(1000),
        output_mtok=Decimal(75) / Decimal(10),
    ),
    "gemini-4-carbon": ModelPrice(
        input_mtok=Decimal(4),
        cache_read_mtok=Decimal(2) / Decimal(10),
        output_mtok=Decimal(20),
    ),
    "gemini-4-argon": ModelPrice(
        input_mtok=Decimal(4),
        cache_read_mtok=Decimal(2) / Decimal(10),
        output_mtok=Decimal(20),
    ),
    "gemini-3.8-flash": ModelPrice(
        input_mtok=Decimal(15) / Decimal(10),
        cache_read_mtok=Decimal(15) / Decimal(100),
        output_mtok=Decimal(75) / Decimal(10),
    ),
    "gemini-3.7-flash": ModelPrice(
        input_mtok=Decimal(15) / Decimal(10),
        cache_read_mtok=Decimal(15) / Decimal(100),
        output_mtok=Decimal(75) / Decimal(10),
    ),
    "gemini-3.6-flash": ModelPrice(
        input_mtok=Decimal(15) / Decimal(10),
        cache_read_mtok=Decimal(15) / Decimal(100),
        output_mtok=Decimal(75) / Decimal(10),
    ),
    "gemini-3.5-flash-lite": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        cache_read_mtok=Decimal(3) / Decimal(100),
        output_mtok=Decimal(25) / Decimal(10),
    ),
    "gemini-3.5-flash": ModelPrice(
        input_mtok=Decimal(15) / Decimal(10),
        cache_read_mtok=Decimal(15) / Decimal(100),
        output_mtok=Decimal(9),
    ),
    "gemini-3-flash-preview": ModelPrice(
        input_mtok=Decimal(5) / Decimal(10),
        cache_read_mtok=Decimal(5) / Decimal(100),
        output_mtok=Decimal(3),
    ),
    "gemini-3.1-pro-preview": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(2), tiers=[Tier(start=200000, price=Decimal(4))]),
        output_mtok=TieredPrices(base=Decimal(12), tiers=[Tier(start=200000, price=Decimal(18))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(2) / Decimal(10), tiers=[Tier(start=200000, price=Decimal(4) / Decimal(10))]
        ),
        cache_write_mtok=Decimal(375) / Decimal(1000),
    ),
    "gemini-3.1-flash-lite-preview": ModelPrice(
        input_mtok=Decimal(25) / Decimal(100),
        cache_read_mtok=Decimal(25) / Decimal(1000),
        output_mtok=Decimal(15) / Decimal(10),
    ),
    "gemma-4-31b-it": ModelPrice(
        input_mtok=Decimal(14) / Decimal(100),
        cache_read_mtok=Decimal(7) / Decimal(100),
        output_mtok=Decimal(4) / Decimal(10),
    ),
    "gemma-4-31B-it": ModelPrice(
        input_mtok=Decimal(14) / Decimal(100),
        cache_read_mtok=Decimal(7) / Decimal(100),
        output_mtok=Decimal(4) / Decimal(10),
    ),
    "gemma-4-26b-a4b-it": ModelPrice(input_mtok=Decimal(13) / Decimal(100), output_mtok=Decimal(4) / Decimal(10)),
    "claude-sonnet-4": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(3), tiers=[Tier(start=200000, price=Decimal(6))]),
        cache_write_mtok=TieredPrices(
            base=Decimal(375) / Decimal(100), tiers=[Tier(start=200000, price=Decimal(75) / Decimal(10))]
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(3) / Decimal(10), tiers=[Tier(start=200000, price=Decimal(6) / Decimal(10))]
        ),
        output_mtok=TieredPrices(base=Decimal(15), tiers=[Tier(start=200000, price=Decimal(225) / Decimal(10))]),
    ),
    "claude-opus-4.1": ModelPrice(
        input_mtok=Decimal(15),
        cache_write_mtok=Decimal(1875) / Decimal(100),
        cache_read_mtok=Decimal(15) / Decimal(10),
        output_mtok=Decimal(75),
    ),
    "claude-sonnet-4.5": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(3), tiers=[Tier(start=200000, price=Decimal(6))]),
        cache_write_mtok=TieredPrices(
            base=Decimal(375) / Decimal(100), tiers=[Tier(start=200000, price=Decimal(75) / Decimal(10))]
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(3) / Decimal(10), tiers=[Tier(start=200000, price=Decimal(6) / Decimal(10))]
        ),
        output_mtok=TieredPrices(base=Decimal(15), tiers=[Tier(start=200000, price=Decimal(225) / Decimal(10))]),
    ),
    "claude-haiku-4.5": ModelPrice(
        input_mtok=Decimal(1),
        cache_write_mtok=Decimal(125) / Decimal(100),
        cache_read_mtok=Decimal(1) / Decimal(10),
        output_mtok=Decimal(5),
    ),
    "claude-opus-4.5": ModelPrice(
        input_mtok=Decimal(5),
        cache_write_mtok=Decimal(625) / Decimal(100),
        cache_read_mtok=Decimal(5) / Decimal(10),
        output_mtok=Decimal(25),
    ),
    "claude-opus-4.6": ModelPrice(
        input_mtok=Decimal(5),
        cache_write_mtok=Decimal(625) / Decimal(100),
        cache_read_mtok=Decimal(5) / Decimal(10),
        output_mtok=Decimal(25),
    ),
    "claude-sonnet-4.6": ModelPrice(
        input_mtok=Decimal(3),
        cache_write_mtok=Decimal(375) / Decimal(100),
        cache_read_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(15),
    ),
    "claude-opus-4-7": ModelPrice(
        input_mtok=Decimal(5),
        cache_write_mtok=Decimal(625) / Decimal(100),
        cache_read_mtok=Decimal(5) / Decimal(10),
        output_mtok=Decimal(25),
    ),
    "claude-opus-4-8": ModelPrice(
        input_mtok=Decimal(5),
        cache_write_mtok=Decimal(625) / Decimal(100),
        cache_read_mtok=Decimal(5) / Decimal(10),
        output_mtok=Decimal(25),
    ),
    "claude-fable-5": ModelPrice(
        input_mtok=Decimal(10),
        cache_write_mtok=Decimal(125) / Decimal(10),
        cache_read_mtok=Decimal(1),
        output_mtok=Decimal(50),
    ),
    "claude-opus-5": ModelPrice(
        input_mtok=Decimal(5),
        cache_write_mtok=Decimal(625) / Decimal(100),
        cache_read_mtok=Decimal(5) / Decimal(10),
        output_mtok=Decimal(25),
    ),
    "claude-sonnet-5": ModelPrice(
        input_mtok=Decimal(3),
        cache_write_mtok=Decimal(375) / Decimal(100),
        cache_read_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(15),
    ),
    "claude-fable-5-2": ModelPrice(
        input_mtok=Decimal(8),
        cache_write_mtok=Decimal(10),
        cache_read_mtok=Decimal(2) / Decimal(10),
        output_mtok=Decimal(40),
    ),
    "claude-fable-5-1": ModelPrice(
        input_mtok=Decimal(10),
        cache_write_mtok=Decimal(125) / Decimal(10),
        cache_read_mtok=Decimal(25) / Decimal(100),
        output_mtok=Decimal(50),
    ),
    "claude-opus-5-5": ModelPrice(
        input_mtok=Decimal(4),
        cache_write_mtok=Decimal(5),
        cache_read_mtok=Decimal(2) / Decimal(10),
        output_mtok=Decimal(20),
    ),
    "claude-sonnet-5-5": ModelPrice(
        input_mtok=Decimal(2),
        cache_write_mtok=Decimal(25) / Decimal(10),
        cache_read_mtok=Decimal(2) / Decimal(10),
        output_mtok=Decimal(10),
    ),
    "claude-haiku-5.5": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(1) / Decimal(10),
            tiers=[Tier(start=100000, price=Decimal(5) / Decimal(10))],
        ),
        cache_write_mtok=TieredPrices(
            base=Decimal(125) / Decimal(1000),
            tiers=[Tier(start=100000, price=Decimal(625) / Decimal(1000))],
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(1) / Decimal(100),
            tiers=[Tier(start=100000, price=Decimal(5) / Decimal(100))],
        ),
        output_mtok=TieredPrices(
            base=Decimal(5) / Decimal(10),
            tiers=[Tier(start=100000, price=Decimal(25) / Decimal(10))],
        ),
    ),
    "claude-opus-5-6": ModelPrice(
        input_mtok=Decimal(4),
        cache_write_mtok=Decimal(5),
        cache_read_mtok=Decimal(2) / Decimal(10),
        output_mtok=Decimal(20),
    ),
    "claude-sonnet-5-6": ModelPrice(
        input_mtok=Decimal(2),
        cache_write_mtok=Decimal(25) / Decimal(10),
        cache_read_mtok=Decimal(1) / Decimal(10),
        output_mtok=Decimal(10),
    ),
    "grok-4.1-fast": ModelPrice(
        input_mtok=Decimal(2) / Decimal(10),
        cache_read_mtok=Decimal(5) / Decimal(100),
        output_mtok=Decimal(5) / Decimal(10),
    ),
    "grok-4.20-beta": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(2), tiers=[Tier(start=200000, price=Decimal(4))]),
        cache_read_mtok=Decimal(2) / Decimal(10),
        output_mtok=TieredPrices(base=Decimal(6), tiers=[Tier(start=200000, price=Decimal(12))]),
    ),
    "grok-4.3": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(125) / Decimal(100), tiers=[Tier(start=200000, price=Decimal(25) / Decimal(10))]
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(2) / Decimal(10), tiers=[Tier(start=200000, price=Decimal(4) / Decimal(10))]
        ),
        output_mtok=TieredPrices(base=Decimal(25) / Decimal(10), tiers=[Tier(start=200000, price=Decimal(5))]),
    ),
    "grok-4.5": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(2), tiers=[Tier(start=200000, price=Decimal(4))]),
        cache_read_mtok=TieredPrices(base=Decimal(5) / Decimal(10), tiers=[Tier(start=200000, price=Decimal(1))]),
        output_mtok=TieredPrices(base=Decimal(6), tiers=[Tier(start=200000, price=Decimal(12))]),
    ),
    "grok-4.6": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(2), tiers=[Tier(start=200000, price=Decimal(4))]),
        cache_read_mtok=TieredPrices(base=Decimal(5) / Decimal(10), tiers=[Tier(start=200000, price=Decimal(1))]),
        output_mtok=TieredPrices(base=Decimal(6), tiers=[Tier(start=200000, price=Decimal(12))]),
    ),
    "grok-4.7": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(2), tiers=[Tier(start=200000, price=Decimal(4))]),
        cache_read_mtok=TieredPrices(base=Decimal(5) / Decimal(10), tiers=[Tier(start=200000, price=Decimal(1))]),
        output_mtok=TieredPrices(base=Decimal(6), tiers=[Tier(start=200000, price=Decimal(12))]),
    ),
    "ergo-1.0": ModelPrice(
        input_mtok=Decimal(1),
        cache_read_mtok=Decimal(3) / Decimal(100),
        cache_write_mtok=Decimal(125) / Decimal(100),
        output_mtok=Decimal(3),
    ),
    "nova-premier-v1": ModelPrice(
        input_mtok=Decimal(25) / Decimal(10),
        cache_read_mtok=Decimal(625) / Decimal(1000),
        output_mtok=Decimal(125) / Decimal(10),
    ),
    "nova-2-lite-v1": ModelPrice(input_mtok=Decimal(3) / Decimal(10), output_mtok=Decimal(25) / Decimal(10)),
    "deepseek-v3.1": ModelPrice(input_mtok=Decimal(56) / Decimal(100), output_mtok=Decimal(168) / Decimal(100)),
    "deepseek-v3.1-terminus": ModelPrice(input_mtok=Decimal(27) / Decimal(100), output_mtok=Decimal(1)),
    "deepseek-v3.2": ModelPrice(input_mtok=Decimal(27) / Decimal(100), output_mtok=Decimal(42) / Decimal(10)),
    "deepseek-r1-0528": ModelPrice(input_mtok=Decimal(79) / Decimal(100), output_mtok=Decimal(4)),
    "deepseek-v4-pro": ModelPrice(
        input_mtok=Decimal(174) / Decimal(100),
        output_mtok=Decimal(348) / Decimal(100),
        cache_read_mtok=Decimal(145) / Decimal(1000),
    ),
    "deepseek-v4-flash": ModelPrice(
        input_mtok=Decimal(14) / Decimal(100),
        output_mtok=Decimal(28) / Decimal(100),
        cache_read_mtok=Decimal(28) / Decimal(1000),
    ),
    "deepseek-v4-flash-0731": ModelPrice(
        input_mtok=Decimal(14) / Decimal(100),
        output_mtok=Decimal(28) / Decimal(100),
        cache_read_mtok=Decimal(28) / Decimal(10000),
    ),
    "deepseek-v4-pro-0813": ModelPrice(
        input_mtok=Decimal(435) / Decimal(1000),
        output_mtok=Decimal(87) / Decimal(100),
        cache_read_mtok=Decimal(3625) / Decimal(1000000),
    ),
    "deepseek-v4.1-flash": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(100),
    ),
    "deepseek-v4.1-flash-1017": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(1000),
    ),
    "deepseek-v4.1-flash-1214": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(1000),
    ),
    "mimo-v2-flash:free": ModelPrice(input_mtok=Decimal(1) / Decimal(10), output_mtok=Decimal(3) / Decimal(10)),
    "mimo-v2-pro": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(1),
            tiers=[Tier(start=256000, price=Decimal(2))],
        ),
        output_mtok=TieredPrices(
            base=Decimal(3),
            tiers=[Tier(start=256000, price=Decimal(6))],
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(2) / Decimal(10),
            tiers=[Tier(start=256000, price=Decimal(4) / Decimal(10))],
        ),
    ),
    "mimo-v2.5": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(4) / Decimal(10),
            tiers=[Tier(start=256000, price=Decimal(8) / Decimal(10))],
        ),
        output_mtok=TieredPrices(
            base=Decimal(2),
            tiers=[Tier(start=256000, price=Decimal(4))],
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(8) / Decimal(100),
            tiers=[Tier(start=256000, price=Decimal(16) / Decimal(100))],
        ),
    ),
    "mimo-v2.5-pro": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(1),
            tiers=[Tier(start=256000, price=Decimal(2))],
        ),
        output_mtok=TieredPrices(
            base=Decimal(3),
            tiers=[Tier(start=256000, price=Decimal(6))],
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(2) / Decimal(10),
            tiers=[Tier(start=256000, price=Decimal(4) / Decimal(10))],
        ),
    ),
    "mimo-v2.6-flash": ModelPrice(
        input_mtok=Decimal(14) / Decimal(100),
        output_mtok=Decimal(28) / Decimal(100),
        cache_read_mtok=Decimal(28) / Decimal(10000),
    ),
    "mimo-v2.6-pro": ModelPrice(
        input_mtok=Decimal(435) / Decimal(1000),
        output_mtok=Decimal(87) / Decimal(100),
        cache_read_mtok=Decimal(36) / Decimal(10000),
    ),
    "glm-4.5": ModelPrice(input_mtok=Decimal(59) / Decimal(100), output_mtok=Decimal(21) / Decimal(10)),
    "glm-4.6": ModelPrice(
        input_mtok=Decimal(6) / Decimal(10),
        output_mtok=Decimal(22) / Decimal(10),
        cache_read_mtok=Decimal(11) / Decimal(100),
    ),
    "glm-4.7": ModelPrice(
        input_mtok=Decimal(6) / Decimal(10),
        output_mtok=Decimal(22) / Decimal(10),
        cache_read_mtok=Decimal(11) / Decimal(100),
    ),
    "glm-5": ModelPrice(
        input_mtok=Decimal(1),
        output_mtok=Decimal(32) / Decimal(10),
        cache_read_mtok=Decimal(2) / Decimal(10),
    ),
    "glm-5.1": ModelPrice(
        input_mtok=Decimal(14) / Decimal(10),
        output_mtok=Decimal(44) / Decimal(10),
        cache_read_mtok=Decimal(26) / Decimal(100),
    ),
    "glm-5.2": ModelPrice(
        input_mtok=Decimal(14) / Decimal(10),
        output_mtok=Decimal(44) / Decimal(10),
        cache_read_mtok=Decimal(26) / Decimal(100),
    ),
    "glm-5.3": ModelPrice(
        input_mtok=Decimal(14) / Decimal(10),
        output_mtok=Decimal(44) / Decimal(10),
        cache_read_mtok=Decimal(26) / Decimal(100),
    ),
    "glm-5.3-flash": ModelPrice(
        input_mtok=Decimal(15) / Decimal(100),
        output_mtok=Decimal(5) / Decimal(10),
        cache_read_mtok=Decimal(3) / Decimal(100),
    ),
    "glm-5.4": ModelPrice(
        input_mtok=Decimal(14) / Decimal(10),
        output_mtok=Decimal(44) / Decimal(10),
        cache_read_mtok=Decimal(26) / Decimal(100),
    ),
    "glm-5-turbo": ModelPrice(
        input_mtok=Decimal(12) / Decimal(10),
        output_mtok=Decimal(4),
        cache_read_mtok=Decimal(24) / Decimal(100),
    ),
    "gpt-oss-120b": ModelPrice(input_mtok=Decimal(1) / Decimal(10), output_mtok=Decimal(5) / Decimal(10)),
    "gpt-oss-20b": ModelPrice(input_mtok=Decimal(5) / Decimal(100), output_mtok=Decimal(2) / Decimal(10)),
    "grok-code-fast-1": ModelPrice(input_mtok=Decimal(2) / Decimal(10), output_mtok=Decimal(15) / Decimal(10)),
    "muse-wonder": ModelPrice(
        input_mtok=Decimal(4),
        output_mtok=Decimal(20),
        cache_read_mtok=Decimal(2) / Decimal(10),
    ),
    "muse-spark-1.1": ModelPrice(
        input_mtok=Decimal(125) / Decimal(100),
        output_mtok=Decimal(425) / Decimal(100),
        cache_read_mtok=Decimal(15) / Decimal(100),
    ),
    "muse-spark-1.2": ModelPrice(
        input_mtok=Decimal(125) / Decimal(100),
        output_mtok=Decimal(425) / Decimal(100),
        cache_read_mtok=Decimal(15) / Decimal(100),
    ),
    "muse-spark-1.3": ModelPrice(
        input_mtok=Decimal(125) / Decimal(100),
        output_mtok=Decimal(425) / Decimal(100),
        cache_read_mtok=Decimal(15) / Decimal(100),
    ),
    "muse-spark-open": ModelPrice(
        input_mtok=Decimal(125) / Decimal(100),
        output_mtok=Decimal(425) / Decimal(100),
        cache_read_mtok=Decimal(15) / Decimal(100),
    ),
    "muse-glimmer-30b": ModelPrice(
        input_mtok=Decimal(35) / Decimal(100),
        output_mtok=Decimal(15) / Decimal(10),
        cache_read_mtok=Decimal(4) / Decimal(100),
    ),
    "muse-glimmer-1.5": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(4) / Decimal(100),
    ),
    "llama-4-maverick": ModelPrice(input_mtok=Decimal(18) / Decimal(100), output_mtok=Decimal(6) / Decimal(10)),
    "codestral-2508": ModelPrice(input_mtok=Decimal(3) / Decimal(10), output_mtok=Decimal(9) / Decimal(10)),
    "mistral-medium-3.1": ModelPrice(input_mtok=Decimal(4) / Decimal(10), output_mtok=Decimal(2)),
    "mistral-large-2512": ModelPrice(input_mtok=Decimal(5) / Decimal(10), output_mtok=Decimal(15) / Decimal(10)),
    "mistral-small-2603": ModelPrice(input_mtok=Decimal(15) / Decimal(100), output_mtok=Decimal(6) / Decimal(10)),
    "mistral-medium-3-5": ModelPrice(input_mtok=Decimal(15) / Decimal(10), output_mtok=Decimal(75) / Decimal(10)),
    "mistral-large-4-0": ModelPrice(
        input_mtok=Decimal(136) / Decimal(100),
        cache_read_mtok=Decimal(14) / Decimal(100),
        output_mtok=Decimal(418) / Decimal(100),
    ),
    "mistral-5-flash": ModelPrice(
        input_mtok=Decimal(21) / Decimal(100),
        cache_read_mtok=Decimal(25) / Decimal(1000),
        output_mtok=Decimal(6) / Decimal(10),
    ),
    "mistral-5-nano": ModelPrice(
        input_mtok=Decimal(105) / Decimal(1000),
        cache_read_mtok=Decimal(125) / Decimal(10000),
        output_mtok=Decimal(3) / Decimal(10),
    ),
    "inkling": ModelPrice(
        input_mtok=Decimal(1),
        cache_read_mtok=Decimal(17) / Decimal(100),
        output_mtok=Decimal(405) / Decimal(100),
    ),
    "inkling-small": ModelPrice(
        input_mtok=Decimal(5) / Decimal(10),
        cache_read_mtok=Decimal(1) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
    ),
    "inkling-2-small": ModelPrice(
        input_mtok=Decimal(15) / Decimal(100),
        cache_read_mtok=Decimal(3) / Decimal(100),
        output_mtok=Decimal(5) / Decimal(10),
    ),
    "inkling-2-mini": ModelPrice(
        input_mtok=Decimal(75) / Decimal(1000),
        cache_read_mtok=Decimal(15) / Decimal(1000),
        output_mtok=Decimal(3) / Decimal(10),
    ),
    "intellect-4": ModelPrice(
        input_mtok=Decimal(1) / Decimal(10),
        cache_read_mtok=Decimal(1) / Decimal(100),
        output_mtok=Decimal(4) / Decimal(10),
    ),
    "kimi-k2": ModelPrice(
        input_mtok=Decimal(6) / Decimal(10),
        output_mtok=Decimal(25) / Decimal(10),
        cache_read_mtok=Decimal(15) / Decimal(100),
    ),
    "kimi-k2-0905": ModelPrice(
        input_mtok=Decimal(6) / Decimal(10),
        output_mtok=Decimal(25) / Decimal(10),
        cache_read_mtok=Decimal(15) / Decimal(100),
    ),
    "kimi-k2-thinking": ModelPrice(
        input_mtok=Decimal(6) / Decimal(10),
        output_mtok=Decimal(25) / Decimal(10),
        cache_read_mtok=Decimal(15) / Decimal(100),
    ),
    "kimi-k2.5": ModelPrice(
        input_mtok=Decimal(6) / Decimal(10),
        output_mtok=Decimal(3),
        cache_read_mtok=Decimal(1) / Decimal(10),
    ),
    "kimi-k2.6": ModelPrice(
        input_mtok=Decimal(95) / Decimal(100),
        output_mtok=Decimal(4),
        cache_read_mtok=Decimal(16) / Decimal(100),
    ),
    "kimi-k2.7-code": ModelPrice(
        input_mtok=Decimal(95) / Decimal(100),
        output_mtok=Decimal(4),
        cache_read_mtok=Decimal(19) / Decimal(100),
    ),
    "kimi-k3": ModelPrice(
        input_mtok=Decimal(3),
        output_mtok=Decimal(15),
        cache_read_mtok=Decimal(3) / Decimal(10),
    ),
    "kimi-k3.1-pro": ModelPrice(
        input_mtok=Decimal(2),
        output_mtok=Decimal(10),
        cache_read_mtok=Decimal(2) / Decimal(10),
    ),
    "kimi-k3.2-flash": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(1000),
    ),
    "laguna-s-2.1": ModelPrice(
        input_mtok=Decimal(1) / Decimal(10),
        cache_read_mtok=Decimal(1) / Decimal(100),
        output_mtok=Decimal(2) / Decimal(10),
    ),
    "longcat-2.0": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(1000),
        output_mtok=Decimal(12) / Decimal(10),
    ),
    "mercury-3": ModelPrice(
        input_mtok=Decimal(2) / Decimal(10),
        cache_read_mtok=Decimal(2) / Decimal(100),
        output_mtok=Decimal(7) / Decimal(10),
    ),
    "mercury-2.5": ModelPrice(
        input_mtok=Decimal(2) / Decimal(10),
        cache_read_mtok=Decimal(2) / Decimal(100),
        output_mtok=Decimal(75) / Decimal(100),
    ),
    "mercury-2": ModelPrice(
        input_mtok=Decimal(25) / Decimal(100),
        cache_read_mtok=Decimal(25) / Decimal(1000),
        output_mtok=Decimal(75) / Decimal(100),
    ),
    "minimax-m2.1": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(3) / Decimal(100),
        cache_write_mtok=Decimal(375) / Decimal(1000),
    ),
    "minimax-m2.5": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(3) / Decimal(100),
    ),
    "minimax-m2.7": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(100),
    ),
    "minimax-m3": ModelPrice(
        input_mtok=Decimal(6) / Decimal(10),
        output_mtok=Decimal(24) / Decimal(10),
        cache_read_mtok=Decimal(12) / Decimal(100),
    ),
    "minimax-m3.1-flash": ModelPrice(
        input_mtok=Decimal(15) / Decimal(100),
        output_mtok=Decimal(6) / Decimal(10),
        cache_read_mtok=Decimal(15) / Decimal(1000),
    ),
    "minimax-m4": ModelPrice(
        input_mtok=Decimal(8) / Decimal(10),
        output_mtok=Decimal(31) / Decimal(10),
        cache_read_mtok=Decimal(5) / Decimal(100),
    ),
    "beam-1.0-501b-a23b": ModelPrice(
        input_mtok=Decimal(4) / Decimal(10),
        output_mtok=Decimal(12) / Decimal(10),
        cache_read_mtok=Decimal(4) / Decimal(100),
    ),
    "nemotron-3.5-super-vl": ModelPrice(
        input_mtok=Decimal(15) / Decimal(100),
        output_mtok=Decimal(5) / Decimal(10),
        cache_read_mtok=Decimal(2) / Decimal(100),
    ),
    "nemotron-3-super-120b-a12b:free": ModelPrice(
        input_mtok=Decimal(1) / Decimal(10),
        output_mtok=Decimal(5) / Decimal(10),
        cache_read_mtok=Decimal(1) / Decimal(10),
    ),
    "nemotron-3.5-lightning:free": ModelPrice(
        input_mtok=Decimal(1) / Decimal(10),
        output_mtok=Decimal(25) / Decimal(100),
        cache_read_mtok=Decimal(5) / Decimal(100),
    ),
    "ling-3.1-flash": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(100),
        output_mtok=Decimal(9) / Decimal(10),
    ),
    "ling-2.6-1t": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(100),
        output_mtok=Decimal(25) / Decimal(10),
    ),
    "ring-2.6-1t": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(100),
        output_mtok=Decimal(25) / Decimal(10),
    ),
    "qwen3-235b-a22b-thinking-2507": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10), output_mtok=Decimal(29) / Decimal(10)
    ),
    "qwen3-coder": ModelPrice(input_mtok=Decimal(29) / Decimal(100), output_mtok=Decimal(12) / Decimal(10)),
    "qwen3-coder-plus": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(1),
            tiers=[Tier(start=32000, price=Decimal(18) / Decimal(10))],
        ),
        output_mtok=TieredPrices(
            base=Decimal(5),
            tiers=[Tier(start=32000, price=Decimal(9))],
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(1) / Decimal(10),
            tiers=[Tier(start=32000, price=Decimal(18) / Decimal(100))],
        ),
    ),
    "qwen3-max": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(12) / Decimal(10), tiers=[Tier(start=128000, price=Decimal(3))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(24) / Decimal(100), tiers=[Tier(start=128000, price=Decimal(6) / Decimal(10))]
        ),
        output_mtok=TieredPrices(base=Decimal(6), tiers=[Tier(start=128000, price=Decimal(15))]),
    ),
    "qwen3-next-80b-a3b-thinking": ModelPrice(
        input_mtok=Decimal(14) / Decimal(100), output_mtok=Decimal(14) / Decimal(10)
    ),
    "qwen3.5-27b": ModelPrice(input_mtok=Decimal(3) / Decimal(10), output_mtok=Decimal(24) / Decimal(10)),
    "qwen3.5-35b-a3b": ModelPrice(input_mtok=Decimal(25) / Decimal(100), output_mtok=Decimal(2)),
    "qwen3.5-397b-a17b": ModelPrice(input_mtok=Decimal(6) / Decimal(10), output_mtok=Decimal(36) / Decimal(10)),
    "qwen3.5-plus-02-15": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(4) / Decimal(10), tiers=[Tier(start=256000, price=Decimal(12) / Decimal(10))]
        ),
        output_mtok=TieredPrices(
            base=Decimal(24) / Decimal(10), tiers=[Tier(start=256000, price=Decimal(72) / Decimal(10))]
        ),
    ),
    "qwen3.5-flash-02-23": ModelPrice(input_mtok=Decimal(1) / Decimal(10), output_mtok=Decimal(4) / Decimal(10)),
    "qwen3.6-plus": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(5) / Decimal(10), tiers=[Tier(start=256000, price=Decimal(2))]),
        output_mtok=TieredPrices(base=Decimal(3), tiers=[Tier(start=256000, price=Decimal(6))]),
    ),
    "qwen3.6-flash": ModelPrice(
        input_mtok=TieredPrices(base=Decimal(25) / Decimal(100), tiers=[Tier(start=256000, price=Decimal(1))]),
        output_mtok=TieredPrices(base=Decimal(15) / Decimal(10), tiers=[Tier(start=256000, price=Decimal(4))]),
        cache_read_mtok=TieredPrices(
            base=Decimal(3125) / Decimal(10000), tiers=[Tier(start=256000, price=Decimal(125) / Decimal(100))]
        ),
        cache_write_mtok=TieredPrices(
            base=Decimal(25) / Decimal(1000), tiers=[Tier(start=256000, price=Decimal(1) / Decimal(10))]
        ),
    ),
    "Qwen3.6-35B-A3B": ModelPrice(input_mtok=Decimal(25) / Decimal(100), output_mtok=Decimal(2)),
    "qwen3.7-max": ModelPrice(
        input_mtok=Decimal(25) / Decimal(10),
        output_mtok=Decimal(75) / Decimal(10),
        cache_read_mtok=Decimal(25) / Decimal(100),
        cache_write_mtok=Decimal(3125) / Decimal(1000),
    ),
    "qwen3.7-flash": ModelPrice(
        input_mtok=TieredPrices(
            base=Decimal(3) / Decimal(100),
            tiers=[
                Tier(start=32000, price=Decimal(1) / Decimal(10)),
                Tier(start=256000, price=Decimal(2) / Decimal(10)),
            ],
        ),
        output_mtok=TieredPrices(
            base=Decimal(13) / Decimal(100),
            tiers=[
                Tier(start=32000, price=Decimal(4) / Decimal(10)),
                Tier(start=256000, price=Decimal(8) / Decimal(10)),
            ],
        ),
        cache_read_mtok=TieredPrices(
            base=Decimal(6) / Decimal(1000),
            tiers=[
                Tier(start=32000, price=Decimal(2) / Decimal(100)),
                Tier(start=256000, price=Decimal(4) / Decimal(100)),
            ],
        ),
        cache_write_mtok=TieredPrices(
            base=Decimal(38) / Decimal(1000),
            tiers=[
                Tier(start=32000, price=Decimal(125) / Decimal(1000)),
                Tier(start=256000, price=Decimal(25) / Decimal(100)),
            ],
        ),
    ),
    "qwen4-max": ModelPrice(
        input_mtok=Decimal(15) / Decimal(10),
        output_mtok=Decimal(45) / Decimal(10),
        cache_read_mtok=Decimal(75) / Decimal(1000),
        cache_write_mtok=Decimal(1875) / Decimal(1000),
    ),
    "qwen4-35b-a3b": ModelPrice(
        input_mtok=Decimal(6) / Decimal(100),
        output_mtok=Decimal(36) / Decimal(100),
        cache_read_mtok=Decimal(3) / Decimal(1000),
        cache_write_mtok=Decimal(75) / Decimal(1000),
    ),
    "qwen3.8-max-0902": ModelPrice(
        input_mtok=Decimal(2),
        output_mtok=Decimal(6),
        cache_read_mtok=Decimal(25) / Decimal(100),
    ),
    "qwen3.8-max": ModelPrice(
        input_mtok=Decimal(2),
        output_mtok=Decimal(6),
        cache_read_mtok=Decimal(25) / Decimal(100),
        cache_write_mtok=Decimal(25) / Decimal(10),
    ),
    "solar-pro4": ModelPrice(
        input_mtok=Decimal(3) / Decimal(10),
        cache_read_mtok=Decimal(6) / Decimal(100),
        output_mtok=Decimal(12) / Decimal(10),
    ),
    "step-3.7-flash": ModelPrice(
        input_mtok=Decimal(2) / Decimal(10),
        cache_read_mtok=Decimal(4) / Decimal(100),
        output_mtok=Decimal(115) / Decimal(100),
    ),
    "step-5": ModelPrice(
        input_mtok=Decimal(1),
        cache_read_mtok=Decimal(1) / Decimal(10),
        output_mtok=Decimal(27) / Decimal(10),
    ),
    "hy4": ModelPrice(
        input_mtok=Decimal(834) / Decimal(1000),
        cache_read_mtok=Decimal(42) / Decimal(1000),
        output_mtok=Decimal(2501) / Decimal(1000),
    ),
    # Calculated with 1 RMB = 0.15 USD
    "hy3": ModelPrice(
        input_mtok=Decimal(15) / Decimal(100),
        cache_read_mtok=Decimal(375) / Decimal(10000),
        output_mtok=Decimal(6) / Decimal(10),
    ),
}


def calc_cost(usage: Usage | RunUsage, model_name: str) -> float:
    usage_for_price = (
        usage
        if isinstance(usage, Usage)
        else Usage(
            input_tokens=usage.input_tokens,
            cache_write_tokens=usage.cache_write_tokens,
            cache_read_tokens=usage.cache_read_tokens,
            output_tokens=usage.output_tokens,
            input_audio_tokens=usage.input_audio_tokens,
            cache_audio_read_tokens=usage.cache_audio_read_tokens,
            output_audio_tokens=usage.output_audio_tokens,
        )
    )
    model_name = model_name.rsplit("/", maxsplit=1)[-1]  # Use the model name without the provider prefix
    if model_name in FALLBACK_DICT:
        model_price = FALLBACK_DICT[model_name]
        return float(model_price.calc_price(usage_for_price)["total_price"])

    try:
        total_price = float(calc_price(usage_for_price, model_ref=model_name).total_price)
    except LookupError as e:
        msg = f"Model price not found for {model_name}"
        raise LookupError(msg) from e
    if total_price > 0.0:
        return total_price
    msg = "Something wrong with the retrieved price. Calculated price is zero."
    raise LookupError(msg)
