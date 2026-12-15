import sys
from decimal import Decimal

from allisall import Allisall, APIError

# Reads the API key from AIA_API_KEY.
with Allisall() as client:
    try:
        # The models replace the whole price table. Rates are per million tokens.
        table = client.cost.set_price_table(
            {
                "models": [
                    {
                        "model": "claude-haiku-5-5",
                        "input_per_million": Decimal("0.1"),
                        "output_per_million": Decimal("0.5"),
                        "cache_read_per_million": Decimal("0.01"),
                        "cache_write_per_million": Decimal("0.125"),
                        "cache_write_long_per_million": Decimal("0.2"),
                        # An event over 100,000 input tokens is priced at the tier's rates.
                        "tiers": [
                            {
                                "prompt_tokens_over": 100000,
                                "input_per_million": Decimal("0.5"),
                                "output_per_million": Decimal("2.5"),
                                "cache_read_per_million": Decimal("0.05"),
                                "cache_write_per_million": Decimal("0.625"),
                                "cache_write_long_per_million": Decimal("1"),
                            }
                        ],
                    },
                    {
                        # A model without cache rates or tiers leaves them out.
                        "model": "gpt-4o",
                        "input_per_million": Decimal("2.5"),
                        "output_per_million": Decimal("10"),
                    },
                ]
            }
        )
        print(f"the price table holds {len(table.models)} models")
    except APIError as err:
        # The API refused the request, for example a key without the write scope.
        sys.exit(f"the API refused the request: {err.status} {err.code} (request {err.request_id})")
