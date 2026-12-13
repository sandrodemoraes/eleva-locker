"""Resolve YouTube embed URLs for Eleva Cam without API keys.

Prefer channel live_stream embed when a UC… channel ID is known so a new
live does not require updating youtube_video_id in /cameras.
"""

from __future__ import annotations

import re
from typing import Any, Mapping, Optional

# Canal Eleva Cam (Serra) — fallback se a URL no banco estiver vazia/errada
DEFAULT_CHANNEL_ID = "UCZwD7aldN9u3Wyl0UneT_Cg"

_CHANNEL_ID_RE = re.compile(r"(UC[\w-]{22})")
_VIDEO_ID_RE = re.compile(r"^[\w-]{11}$")


def extrair_channel_id(valor: Optional[str]) -> Optional[str]:
    """Extrai UC… de URL, handle page path, ou ID puro."""
    if not valor:
        return None
    texto = valor.strip()
    if _CHANNEL_ID_RE.fullmatch(texto):
        return texto
    m = _CHANNEL_ID_RE.search(texto)
    if m:
        return m.group(1)
    return None


def channel_id_da_camera(camera: Mapping[str, Any], slug: Optional[str] = None) -> Optional[str]:
    """Channel ID da câmera; seed Serra usa DEFAULT se URL vazia."""
    url = ""
    try:
        url = camera["youtube_channel_url"] or ""
    except (KeyError, IndexError, TypeError):
        url = (camera.get("youtube_channel_url") if hasattr(camera, "get") else "") or ""

    cid = extrair_channel_id(url)
    if cid:
        return cid

    cam_slug = slug
    if not cam_slug:
        try:
            cam_slug = camera["slug"]
        except (KeyError, IndexError, TypeError):
            cam_slug = camera.get("slug") if hasattr(camera, "get") else None

    if cam_slug == "serra-do-rio-do-rastro":
        return DEFAULT_CHANNEL_ID
    return None


def video_id_da_camera(camera: Mapping[str, Any]) -> Optional[str]:
    try:
        vid = (camera["youtube_video_id"] or "").strip()
    except (KeyError, IndexError, TypeError):
        vid = ((camera.get("youtube_video_id") if hasattr(camera, "get") else "") or "").strip()
    if vid and _VIDEO_ID_RE.match(vid):
        return vid
    return None


def embed_src(
    camera: Mapping[str, Any],
    *,
    autoplay: int = 1,
    mute: int = 0,
    controls: Optional[int] = None,
    prefer_channel_live: bool = True,
) -> Optional[str]:
    """
    URL do iframe.

    1) Se houver channel ID → embed/live_stream?channel=UC… (segue a live atual)
    2) Senão → embed/{video_id} (fallback manual / gravação)
    """
    params = [
        f"autoplay={int(autoplay)}",
        f"mute={int(mute)}",
        "rel=0",
        "modestbranding=1",
        "playsinline=1",
    ]
    if controls is not None:
        params.append(f"controls={int(controls)}")
    qs = "&".join(params)

    if prefer_channel_live:
        cid = channel_id_da_camera(camera)
        if cid:
            return f"https://www.youtube.com/embed/live_stream?channel={cid}&{qs}"

    vid = video_id_da_camera(camera)
    if vid:
        return f"https://www.youtube.com/embed/{vid}?{qs}"

    # Último recurso: canal padrão da Serra mesmo sem preferência explícita
    cid = channel_id_da_camera(camera)
    if cid:
        return f"https://www.youtube.com/embed/live_stream?channel={cid}&{qs}"
    return None


def tem_embed(camera: Mapping[str, Any]) -> bool:
    return embed_src(camera) is not None
