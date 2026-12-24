# -*- coding: utf-8 -*-
"""Fonts, KaTeX auto-render, CSS dark theme và cấu hình trang."""
from __future__ import annotations

from nicegui import ui

from config import KATEX_VERSION

_HEAD = f"""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist/contrib/auto-render.min.js"></script>
<script>
(function () {{
  const KATEX_OPTIONS = {{
    throwOnError: false,
    strict: false,
    trust: false,
    macros: {{
      '\\\\dd': '\\\\mathrm{{d}}',
      '\\\\ddx': '\\\\,\\\\mathrm{{d}}x',
      '\\\\ddy': '\\\\,\\\\mathrm{{d}}y',
      '\\\\ddt': '\\\\,\\\\mathrm{{d}}t',
      '\\\\R': '\\\\mathbb{{R}}',
      '\\\\C': '\\\\mathbb{{C}}',
      '\\\\N': '\\\\mathbb{{N}}',
      '\\\\Z': '\\\\mathbb{{Z}}',
      '\\\\Q': '\\\\mathbb{{Q}}'
    }},
    delimiters: [
      {{left: '$$', right: '$$', display: true}},
      {{left: '\\\\[', right: '\\\\]', display: true}},
      {{left: '\\\\(', right: '\\\\)', display: false}},
      {{left: '$', right: '$', display: false}}
    ]
  }};

  function isMathNode(node) {{
    return node && node.nodeType === 1 && node.classList &&
      node.classList.contains('calchub-math') && !node.dataset.chRendered;
  }}

  function renderNode(node) {{
    if (!window.renderMathInElement) return;
    try {{
      window.renderMathInElement(node, KATEX_OPTIONS);
    }} catch (err) {{
      console.warn('[CalcHub] KaTeX render failed', err);
    }}
    node.dataset.chRendered = '1';
  }}

  function sweep(root) {{
    if (!root) return;
    if (root.nodeType === 1 && isMathNode(root)) renderNode(root);
    if (root.querySelectorAll) {{
      root.querySelectorAll('.calchub-math:not([data-ch-rendered])').forEach(renderNode);
    }}
  }}

  function boot() {{
    sweep(document.body);
    const observer = new MutationObserver(function (mutations) {{
      for (const mutation of mutations) {{
        for (const added of mutation.addedNodes) {{
          if (added.nodeType === 1) sweep(added);
        }}
      }}
    }});
    observer.observe(document.body, {{childList: true, subtree: true}});
  }}

  if (document.readyState === 'loading') {{
    document.addEventListener('DOMContentLoaded', boot);
  }} else {{
    boot();
  }}
  window.addEventListener('load', function () {{ sweep(document.body); }});
}})();
</script>
<style>
  :root {{
    --ch-bg: #0B0F17;
    --ch-card: #151B26;
    --ch-border: rgba(255, 255, 255, 0.10);
    --ch-cyan: #22D3EE;
    --ch-orange: #FB923C;
    --ch-text: #E6EDF7;
    --ch-muted: #94A3B8;
    --ch-faint: #64748B;
  }}
  html, body, .q-page, .nicegui-content {{
    background: var(--ch-bg) !important;
    color: var(--ch-text);
    font-family: 'Be Vietnam Pro', ui-sans-serif, system-ui, -apple-system, sans-serif;
  }}
  .nicegui-content {{ padding: 0 !important; }}
  body {{ overflow-x: hidden; }}
  .q-header {{ background: #0B0F17 !important; border-bottom: 1px solid var(--ch-border); }}
  .q-field--dark .q-field__control, .q-field--dark .q-field__native {{ color: var(--ch-text); }}
  .ch-card {{
    background: var(--ch-card);
    border: 1px solid var(--ch-border);
    border-radius: 14px;
  }}
  .ch-card-hover {{ transition: border-color .16s ease, box-shadow .16s ease, transform .16s ease; }}
  .ch-card-hover:hover {{
    border-color: rgba(34, 211, 238, .45);
    box-shadow: 0 0 0 1px rgba(34, 211, 238, .12), 0 10px 32px rgba(0, 0, 0, .38);
  }}
  .ch-chip {{
    display: inline-flex; align-items: center; gap: 4px;
    border: 1px solid var(--ch-border); border-radius: 999px;
    padding: 2px 8px; font-size: 10px; color: var(--ch-muted);
    background: rgba(255, 255, 255, .03);
  }}
  .ch-scroll {{ scrollbar-width: thin; scrollbar-color: #2b3648 transparent; }}
  .ch-scroll::-webkit-scrollbar {{ width: 8px; height: 8px; }}
  .ch-scroll::-webkit-scrollbar-thumb {{ background: #2b3648; border-radius: 8px; }}
  .ch-scroll::-webkit-scrollbar-track {{ background: transparent; }}
  .calchub-math {{ max-width: 100%; }}
  .calchub-block {{ display: block; width: 100%; overflow-x: auto; overflow-y: visible; }}
  .calchub-block .katex-display {{ margin: .3em 0; }}
  .calchub-block::-webkit-scrollbar {{ height: 6px; }}
  .ch-answer {{ width: 100%; min-width: 0; text-align: left; overflow-x: auto; overflow-y: visible; }}
  .ch-answer .katex-display {{ text-align: left; }}
  .katex-display {{ max-width: 100%; }}
  .katex {{ font-size: 1.02em; }}
  /* Vietnamese text inside \\text{{...}} should use the Vietnamese UI font,
     not KaTeX_Main (which lacks precomposed Vietnamese glyphs). */
  .katex .mord.text, .katex .mord.text *, .katex .text {{ font-family: 'Be Vietnam Pro', ui-sans-serif, sans-serif !important; }}
  .katex-error {{ color: var(--ch-orange) !important; }}
  code, pre, .ch-mono, textarea.ch-mono {{ font-family: 'JetBrains Mono', ui-monospace, monospace; }}
  a {{ color: inherit; text-decoration: none; }}
  .ch-kw {{
    display: inline-flex; align-items: center; gap: 4px; cursor: pointer;
    border: 1px solid rgba(34, 211, 238, .28); border-radius: 999px;
    padding: 4px 10px; font-size: 11.5px; color: #67E8F9;
    background: rgba(34, 211, 238, .07); transition: all .14s ease; white-space: nowrap;
    font-family: 'Be Vietnam Pro', sans-serif;
  }}
  .ch-kw:hover {{ background: rgba(34, 211, 238, .16); border-color: rgba(34, 211, 238, .55); }}
  .ch-suggest {{
    background: #121926; border: 1px solid rgba(34, 211, 238, .28);
    border-radius: 10px; overflow: hidden; box-shadow: 0 14px 34px rgba(0, 0, 0, .45);
  }}
  .ch-suggest-item {{
    display: flex; flex-direction: column; gap: 2px; padding: 8px 11px;
    cursor: pointer; border-bottom: 1px solid rgba(255, 255, 255, .05);
    transition: background .12s ease;
  }}
  .ch-suggest-item:last-child {{ border-bottom: none; }}
  .ch-suggest-item:hover {{ background: rgba(34, 211, 238, .10); }}
  .ch-nav-link {{
    cursor: pointer; padding: 6px 10px; border-radius: 8px; font-size: 12.5px;
    color: #94A3B8; transition: all .14s ease; white-space: nowrap;
  }}
  .ch-nav-link:hover {{ color: #E6EDF7; background: rgba(255, 255, 255, .05); }}
  .ch-nav-link.active {{ color: #22D3EE; background: rgba(34, 211, 238, .10); }}
</style>
"""


def inject_assets() -> None:
    ui.add_head_html(_HEAD, shared=True)
    try:
        ui.dark_mode().enable()
    except Exception:  # pragma: no cover
        pass


def set_body_scroll(locked: bool) -> None:
    value = 'overflow:hidden' if locked else 'overflow:auto'
    try:
        for selector in ('html', 'body'):
            ui.query(selector).style(value)
        if locked:
            ui.run_javascript('window.scrollTo(0, 0)')
    except Exception:  # pragma: no cover
        pass

