import sys

from allisall import Allisall, APIError

# Reads the API key from AIA_API_KEY.
with Allisall() as client:
    try:
        table = client.cost.get_price_table()
        for rate in table.models:
            print(
                f"{rate.model}: {rate.input_per_million} in, {rate.output_per_million} out,"
                f" per million tokens in {table.currency}"
            )
            # A cache rate is None when unset.
            if rate.cache_read_per_million is not None:
                print(f"  cache reads: {rate.cache_read_per_million}")
            for tier in rate.tiers:
                print(
                    f"  over {tier.prompt_tokens_over} input tokens:"
                    f" {tier.input_per_million} in, {tier.output_per_million} out"
                )
    except APIError as err:
        # The API refused the request, for example a key without the read scope.
        sys.exit(f"the API refused the request: {err.status} {err.code} (request {err.request_id})")
