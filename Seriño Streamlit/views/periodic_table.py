def render_poster_chart(
    selected_number: int,
    matched_nums: set[int],
    category_filter: str,
    state_filter: str,
    has_filter: bool,
) -> None:
    chips_html = ''.join(
        f'<span class="pt-chip"><i style="background:{bg};border-color:{bd};"></i>{html.escape(label)}</span>'
        for label, bg, bd in LEGEND_ITEMS
    )
    grp_html = ''.join(
        f'<div class="pt-grp-hdr">'
        f'<span class="pt-grp-num">{g}</span>'
        f'<span class="pt-grp-cas">{GROUP_LABELS[g]}</span>'
        f'</div>'
        for g in range(1, 19)
    )

    parts = [
        '<style>'
        '.pt-poster-wrap{background:#ffffff;color:#111827;border-radius:14px;padding:22px 18px 26px;'
        'box-shadow:0 14px 36px rgba(2,6,23,0.35);overflow-x:auto;width:100%;box-sizing:border-box;}'
        '.pt-poster-inner{min-width:1040px;}'
        '.pt-poster-title{text-align:center;font-size:clamp(1.35rem,2.5vw,2.15rem);font-weight:900;'
        'letter-spacing:-0.02em;color:#0f172a;margin:0 0 14px;}'
        '.pt-top-meta{display:grid;grid-template-columns:1fr 3.6fr 1fr;gap:8px;align-items:center;margin-bottom:10px;}'
        '.pt-inset-box{display:grid;grid-template-columns:1fr 1.35fr;gap:14px;align-items:center;'
        'background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:10px 14px;}'
        '.pt-key-strip{display:flex;align-items:center;justify-content:center;gap:10px;}'
        '.pt-key-left,.pt-key-right{font-size:9px;font-weight:700;color:#1e293b;line-height:1.65;white-space:nowrap;}'
        '.pt-key-left{text-align:right;}'
        '.pt-key-right{text-align:left;}'
        '.pt-key-sample{width:76px;border:1.5px solid #64748b;background:#f1f5f9;border-radius:4px;padding:4px;text-align:center;flex-shrink:0;}'
        '.pt-key-sample .s-num{font-size:8px;font-weight:700;}'
        '.pt-key-sample .s-sym{font-size:18px;font-weight:900;line-height:1.05;}'
        '.pt-key-sample .s-name{font-size:7.6px;font-weight:700;}'
        '.pt-key-sample .s-mass{font-size:6.8px;color:#334155;}'
        '.pt-legend-strip{display:flex;flex-direction:column;gap:5px;font-size:8.4px;}'
        '.pt-legend-row{display:flex;flex-wrap:wrap;align-items:center;gap:4px 9px;}'
        '.pt-state-tag{font-weight:800;}'
        '.pt-chip{display:inline-flex;align-items:center;gap:4px;font-weight:600;white-space:nowrap;}'
        '.pt-chip i{display:inline-block;width:9px;height:9px;border:1px solid;border-radius:2px;}'
        '.pt-main-grid{display:grid;grid-template-columns:repeat(18,minmax(0,1fr));gap:4px;align-items:stretch;}'
        '.pt-grp-hdr{text-align:center;line-height:1.2;padding:2px 0 6px;color:#111827;}'
        '.pt-grp-num{display:block;font-size:11px;font-weight:800;}'
        '.pt-grp-cas{display:block;font-size:8.5px;font-weight:700;color:#334155;}'
        '.pt-tile{border:1px solid;border-radius:3px;padding:4px 2px;min-height:82px;'
        'display:flex;flex-direction:column;align-items:center;justify-content:space-between;'
        'box-sizing:border-box;min-width:0;overflow:hidden;}'
        '.pt-tile.is-dimmed{opacity:0.22;filter:grayscale(0.65);}'
        '.pt-tile.is-selected{outline:3px solid #0f172a;outline-offset:-1px;'
        'box-shadow:0 0 0 2px #ffffff,0 0 0 5px #2563eb;opacity:1;filter:none;z-index:3;}'
        '.pt-num{width:100%;text-align:center;font-size:9px;font-weight:700;color:#111827;line-height:1.1;}'
        '.pt-sym{font-size:19px;font-weight:900;color:#0f172a;line-height:1.05;letter-spacing:-0.03em;}'
        '.pt-name{font-size:7.8px;font-weight:700;line-height:1.1;text-align:center;max-width:100%;'
        'overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}'
        '.pt-mass{font-size:7.1px;font-weight:600;color:#1f2937;line-height:1.1;}'
        '.pt-shells{font-size:6.5px;font-weight:600;color:#334155;line-height:1.1;}'
        '.pt-series-stub{border:1px solid #cbd5e1;background:#f8fafc;border-radius:3px;'
        'display:flex;flex-direction:column;align-items:center;justify-content:center;'
        'font-size:8.2px;font-weight:700;color:#1e293b;text-align:center;padding:4px 2px;gap:2px;}'
        '.pt-fblock-grid{display:grid;grid-template-columns:repeat(18,minmax(0,1fr));gap:4px;margin-top:16px;}'
        '</style>'
        '<div class="pt-poster-wrap"><div class="pt-poster-inner">'
        '<h2 class="pt-poster-title">Periodic Table of the Elements</h2>'
        '<div class="pt-top-meta">'
        '<div style="font-size:10px;font-weight:700;color:#475569;text-align:center;">Group 1 · H</div>'
        '<div class="pt-inset-box">'
        '<div class="pt-key-strip">'
        '<div class="pt-key-left">Atomic Number &rarr;<br>Name &rarr;<br>Shells &rarr;</div>'
        '<div class="pt-key-sample">'
        '<div class="s-num">1</div><div class="s-sym">H</div>'
        '<div class="s-name">Hydrogen</div><div class="s-mass">1.008</div>'
        '</div>'
        '<div class="pt-key-right">&larr; Symbol<br>&larr; Atomic Weight</div>'
        '</div>'
        '<div class="pt-legend-strip">'
        '<div class="pt-legend-row">'
        '<strong>State:</strong>'
        f'<span class="pt-state-tag" style="color:{STATE_COLORS["gas"]};">GAS</span>'
        f'<span class="pt-state-tag" style="color:{STATE_COLORS["liquid"]};">LIQUID</span>'
        f'<span class="pt-state-tag" style="color:{STATE_COLORS["solid"]};">SOLID</span>'
        f'<span class="pt-state-tag" style="color:{STATE_COLORS["unknown"]};">UNK</span>'
        '</div>'
        f'<div class="pt-legend-row">{chips_html}</div>'
        '</div>'
        '</div>'
        '<div style="font-size:10px;font-weight:700;color:#475569;text-align:center;">Group 18 · He</div>'
        '</div>'
        f'<div class="pt-main-grid">{grp_html}'
    ]

    for e in ELEMENTS:
        num = int(e['number'])
        if (57 <= num <= 71) or (89 <= num <= 103):
            continue
        row = int(e.get('row', e.get('period', 1))) + 1
        col = int(e.get('column', 1))
        dimmed = has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter)
        parts.append(_tile_html(e, col, row, selected=(num == selected_number), dimmed=dimmed))

    parts.append(
        '<div class="pt-series-stub" style="grid-column:3;grid-row:7;">57–71<br>La–Lu</div>'
        '<div class="pt-series-stub" style="grid-column:3;grid-row:8;">89–103<br>Ac–Lr</div>'
    )

    parts.append('</div><div class="pt-fblock-grid">')

    for idx, num in enumerate(range(57, 72)):
        e = ELEMENTS_BY_NUM.get(num)
        if e:
            dimmed = has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter)
            parts.append(_tile_html(e, 4 + idx, 1, selected=(num == selected_number), dimmed=dimmed))

    for idx, num in enumerate(range(89, 104)):
        e = ELEMENTS_BY_NUM.get(num)
        if e:
            dimmed = has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter)
            parts.append(_tile_html(e, 4 + idx, 2, selected=(num == selected_number), dimmed=dimmed))

    parts.append('</div></div></div>')
    st.html(''.join(parts))
