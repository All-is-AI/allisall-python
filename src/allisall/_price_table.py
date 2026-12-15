"""The price table's read-to-write helpers: the request body that sets the table a read returned.

The generated `PriceTable` and `ModelRate` take these classes as bases, so each gains `to_input`.
They declare no field, so the generated dataclasses' fields are unchanged. The members they
read are declared for the type checker alone: at run time they would join the dataclass's
annotations, where their names cannot be resolved.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence
    from decimal import Decimal

    from ._generated.requests import ModelRateInput, PriceTableSet, PriceTierInput
    from ._generated.responses import ModelRate, PriceTier


class PriceTableBase:
    """The base of `PriceTable`."""

    __slots__ = ()
    if TYPE_CHECKING:
        currency: str
        models: Sequence[ModelRate]

    def to_input(self) -> PriceTableSet:
        """The body that sets this price table: the same currency and models, each rate with
        the digits it was read with. Pass it to `cost.set_price_table`, changed or as it is."""
        return {"currency": self.currency, "models": [rate.to_input() for rate in self.models]}


class ModelRateBase:
    """The base of `ModelRate`."""

    __slots__ = ()
    if TYPE_CHECKING:
        model: str
        input_per_million: Decimal
        output_per_million: Decimal
        cache_read_per_million: Decimal | None
        cache_write_per_million: Decimal | None
        cache_write_long_per_million: Decimal | None
        tiers: Sequence[PriceTier]

    def to_input(self) -> ModelRateInput:
        """The request form of this model's rates: the same model, rates and tiers. A cache
        rate that is `None`, unset, is left out."""
        rate: ModelRateInput = {
            "model": self.model,
            "input_per_million": self.input_per_million,
            "output_per_million": self.output_per_million,
        }
        if self.cache_read_per_million is not None:
            rate["cache_read_per_million"] = self.cache_read_per_million
        if self.cache_write_per_million is not None:
            rate["cache_write_per_million"] = self.cache_write_per_million
        if self.cache_write_long_per_million is not None:
            rate["cache_write_long_per_million"] = self.cache_write_long_per_million
        tiers: list[PriceTierInput] = []
        for tier in self.tiers:
            band: PriceTierInput = {
                "prompt_tokens_over": tier.prompt_tokens_over,
                "input_per_million": tier.input_per_million,
                "output_per_million": tier.output_per_million,
            }
            if tier.cache_read_per_million is not None:
                band["cache_read_per_million"] = tier.cache_read_per_million
            if tier.cache_write_per_million is not None:
                band["cache_write_per_million"] = tier.cache_write_per_million
            if tier.cache_write_long_per_million is not None:
                band["cache_write_long_per_million"] = tier.cache_write_long_per_million
            tiers.append(band)
        rate["tiers"] = tiers
        return rate
