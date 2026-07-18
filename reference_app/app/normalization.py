import re
import unicodedata
from dataclasses import dataclass

from app.models import RequestInput

WHITESPACE = re.compile(r"\s+")
CONTROL_CATEGORIES = {"Cc", "Cf"}
NEGATIONS = frozenset({"no", "nunca", "sin", "tampoco"})


def normalize_text(value: str) -> str:
    """Normalize representation without removing words or changing meaning."""
    nfkc = unicodedata.normalize("NFKC", value)
    without_controls = "".join(
        " " if unicodedata.category(char) in CONTROL_CATEGORIES else char
        for char in nfkc
    )
    return WHITESPACE.sub(" ", without_controls).strip()


def canonicalize(value: str) -> str:
    """Build a comparison-only representation; negations remain intact."""
    return normalize_text(value).casefold()


@dataclass(frozen=True)
class NormalizedRequest:
    original: RequestInput
    cliente: str
    canal: str
    descripcion: str
    producto: str
    ciudad: str
    comentarios_adicionales: str


def normalize_for_prompt(request: RequestInput) -> NormalizedRequest:
    return NormalizedRequest(
        original=request,
        cliente=normalize_text(request.cliente),
        canal=normalize_text(request.canal),
        descripcion=normalize_text(request.descripcion),
        producto=normalize_text(request.producto),
        ciudad=normalize_text(request.ciudad),
        comentarios_adicionales=normalize_text(request.comentarios_adicionales),
    )
