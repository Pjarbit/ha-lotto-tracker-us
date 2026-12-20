# Lotto Tracker US

![Lotto Tracker US](media/icon.png)

Shows the current Powerball and Mega Millions jackpots and cash values, plus the last winning numbers and draw dates for Powerball, Mega Millions and Millionaire for Life, in Home Assistant.

## Installation

1. Open HACS in Home Assistant.
2. Search for **Lotto Tracker US** and download it.
3. Restart Home Assistant.
4. Go to **Settings → Devices & Services → Add Integration** and choose **Lotto Tracker US**.
5. Pick how often to check for new results (default: every 6 hours, 4 times a day).

## Settings

To change how often it checks for new results, open the integration in **Settings → Devices & Services** and click **Configure**. Choices are every 1, 2, 3, 4, 6, 12 or 24 hours.

## Sensors

| Powerball | Mega Millions | Shows |
|---|---|---|
| `sensor.powerball_jackpot_current` | `sensor.mega_millions_jackpot_current` | Current jackpot (USD) |
| `sensor.powerball_jackpot_current_abbr` | `sensor.mega_millions_jackpot_current_abbr` | Current jackpot, short form, e.g. "95.0 million" |
| `sensor.powerball_cash_value_current` | `sensor.mega_millions_cash_value_current` | Current cash value (USD) |
| `sensor.powerball_cash_value_current_abbr` | `sensor.mega_millions_cash_value_current_abbr` | Current cash value, short form |
| `sensor.powerball_prev_numbers` | `sensor.mega_millions_prev_numbers` | Last winning numbers, e.g. "1, 28, 34, 39, 44 + 16" |
| `sensor.powerball_prev_power_play` | (none) | Last Power Play multiplier |
| `sensor.powerball_prev_draw` | `sensor.mega_millions_prev_draw` | Date of the last draw (MM/DD/YYYY, Eastern time) |
| `sensor.powerball_next_draw` | `sensor.mega_millions_next_draw` | Date of the next draw (MM/DD/YYYY, Eastern time) |
| `sensor.powerball_prev_won` | `sensor.mega_millions_prev_won` | Date the jackpot was last won |

**Millionaire for Life** (3 sensors):

| Entity ID | Shows |
|---|---|
| `sensor.millionaire_for_life_prev_numbers` | Last winning numbers, e.g. "6, 11, 20, 21, 28 + 5" |
| `sensor.millionaire_for_life_prev_draw` | Date of the last draw (MM/DD/YYYY, Eastern time) |
| `sensor.millionaire_for_life_next_draw` | Date of the next draw (MM/DD/YYYY, Eastern time) |

Millionaire for Life has a fixed top prize ($1 million a year for life), so the data source has no jackpot or cash value for it, and no Prev Won.

**Prev Won** is worked out by the integration: when the jackpot drops below 90% of the previous jackpot, the last draw date is saved as the win date. It stays empty until the first drop is seen after you install.

If the website can't be reached, the sensors keep their last values until the next successful check.

## Dashboard cards

All cards need [button-card](https://github.com/custom-cards/button-card), which you can download from HACS. To use one, add a **Manual** card to your dashboard and paste the YAML. Each card comes in two sizes: **Phone (small screen)** (fits two side by side on a phone) and **Larger screen**.

### Combined single cards

One single card for each game, with everything combined into that one card. They all have the same layout. The logo on these cards (the colored $ ball) can't be changed.

![Powerball and Mega Millions combined single cards](media/single_cards.png) ![Millionaire for Life combined single card](media/single_card_millionaire_for_life.png)

<details>
<summary>Combined single card, Powerball: Phone (small screen)</summary>

```yaml
type: custom:button-card
entity: sensor.powerball_jackpot_current
show_icon: false
show_name: false
show_state: false
show_label: false
tap_action:
  action: more-info
hold_action:
  action: none
custom_fields:
  c: |-
    [[[
      const st = id => (states[id] ? states[id].state : '');
      const sep = `<div style="height:1px;background:rgba(255,255,255,0.08);margin:10px 0"></div>`;
      const head = `<div style="display:flex;align-items:center;justify-content:center;gap:10px"><span style="flex:none;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #ff8a80 0%, #c9302c 48%, #6e1210 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#ffffff;font-weight:700;font-size:20px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:2px;font-size:15px"><span style="color:rgba(255,255,255,0.9)">POWER</span><span style="color:#00ADB5">BALL</span></span></div>`;
      const money = `<div style="text-align:center;line-height:1.35"><div style="color:#00ADB5;font-size:12px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:24px;white-space:nowrap">${st('sensor.powerball_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:12px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.powerball_cash_value_current_abbr')}</span></div></div>`;
      const parts = st('sensor.powerball_prev_numbers').split('+');
      const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
      const special = (parts[1] || '').trim();
      const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
      const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 24, 11)).join('') + (special ? ball(special, '#ff8a80', '#c9302c', '#6e1210', '#ffffff', 24, 11) : '');
      const row = (a, b) => `<div style="display:flex;justify-content:space-between"><span>${a}</span><span>${b}</span></div>`;
      const won = st('sensor.powerball_prev_won');
      const nums = `<div style="display:grid;grid-template-columns:repeat(3,24px);justify-content:center;gap:2px">${balls}</div><div style="color:#B8C7D3;font-size:12px;margin-top:8px;line-height:1.5">${row('Drawn', st('sensor.powerball_prev_draw'))}${row('Next draw', st('sensor.powerball_next_draw'))}${row('Last win', ['', 'unknown', 'unavailable'].includes(won) ? 'UNK' : won)}</div>`;
      const v = Number(st('sensor.powerball_jackpot_current'));
      const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
      const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
      const bar = `<div style="position:relative;height:10px;background:#1d2124;border-radius:5px"><div style="width:${pct}%;height:10px;background:#00ADB5;border-radius:5px;${flash}"></div><div style="position:absolute;left:50%;top:-3px;width:2px;height:16px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:15px;margin-top:6px;font-size:11px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div>`;
      return `<div style="width:100%">${head}${sep}${money}${sep}${nums}${sep}${bar}</div>`;
    ]]]
styles:
  grid:
  - grid-template-areas: '"c"'
  - grid-template-columns: 1fr
  - grid-template-rows: 1fr
  custom_fields:
    c:
    - grid-area: c
    - align-self: start
  card:
  - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
  - border-radius: 16px
  - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
  - padding: 15px
  - box-sizing: border-box
  - overflow: hidden
  - position: relative
extra_styles: |
  @keyframes lottoflash {
    0%, 100% { opacity: 1; }
    50% { opacity: 0; }
  }
```

</details>

<details>
<summary>Combined single card, Mega Millions: Phone (small screen)</summary>

```yaml
type: custom:button-card
entity: sensor.mega_millions_jackpot_current
show_icon: false
show_name: false
show_state: false
show_label: false
tap_action:
  action: more-info
hold_action:
  action: none
custom_fields:
  c: |-
    [[[
      const st = id => (states[id] ? states[id].state : '');
      const sep = `<div style="height:1px;background:rgba(255,255,255,0.08);margin:10px 0"></div>`;
      const head = `<div style="display:flex;align-items:center;justify-content:center;gap:10px"><span style="flex:none;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #ffe08a 0%, #d9a21b 48%, #7a5600 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#2b1d00;font-weight:700;font-size:20px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:2px;font-size:15px"><span style="color:rgba(255,255,255,0.9)">MEGA</span><span style="color:#00ADB5">MILLIONS</span></span></div>`;
      const money = `<div style="text-align:center;line-height:1.35"><div style="color:#00ADB5;font-size:12px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:24px;white-space:nowrap">${st('sensor.mega_millions_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:12px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.mega_millions_cash_value_current_abbr')}</span></div></div>`;
      const parts = st('sensor.mega_millions_prev_numbers').split('+');
      const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
      const special = (parts[1] || '').trim();
      const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
      const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 24, 11)).join('') + (special ? ball(special, '#ffe08a', '#d9a21b', '#7a5600', '#2b1d00', 24, 11) : '');
      const row = (a, b) => `<div style="display:flex;justify-content:space-between"><span>${a}</span><span>${b}</span></div>`;
      const won = st('sensor.mega_millions_prev_won');
      const nums = `<div style="display:grid;grid-template-columns:repeat(3,24px);justify-content:center;gap:2px">${balls}</div><div style="color:#B8C7D3;font-size:12px;margin-top:8px;line-height:1.5">${row('Drawn', st('sensor.mega_millions_prev_draw'))}${row('Next draw', st('sensor.mega_millions_next_draw'))}${row('Last win', ['', 'unknown', 'unavailable'].includes(won) ? 'UNK' : won)}</div>`;
      const v = Number(st('sensor.mega_millions_jackpot_current'));
      const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
      const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
      const bar = `<div style="position:relative;height:10px;background:#1d2124;border-radius:5px"><div style="width:${pct}%;height:10px;background:#00ADB5;border-radius:5px;${flash}"></div><div style="position:absolute;left:50%;top:-3px;width:2px;height:16px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:15px;margin-top:6px;font-size:11px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div>`;
      return `<div style="width:100%">${head}${sep}${money}${sep}${nums}${sep}${bar}</div>`;
    ]]]
styles:
  grid:
  - grid-template-areas: '"c"'
  - grid-template-columns: 1fr
  - grid-template-rows: 1fr
  custom_fields:
    c:
    - grid-area: c
    - align-self: start
  card:
  - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
  - border-radius: 16px
  - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
  - padding: 15px
  - box-sizing: border-box
  - overflow: hidden
  - position: relative
extra_styles: |
  @keyframes lottoflash {
    0%, 100% { opacity: 1; }
    50% { opacity: 0; }
  }
```

</details>

<details>
<summary>Combined single card, Millionaire for Life: Phone (small screen)</summary>

```yaml
type: custom:button-card
entity: sensor.millionaire_for_life_prev_numbers
show_icon: false
show_name: false
show_state: false
show_label: false
tap_action:
  action: more-info
hold_action:
  action: none
custom_fields:
  c: |-
    [[[
      const st = id => (states[id] ? states[id].state : '');
      const sep = `<div style="height:1px;background:rgba(255,255,255,0.08);margin:10px 0"></div>`;
      const head = `<div style="display:flex;align-items:center;justify-content:center;gap:10px"><span style="flex:none;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #8fe3b0 0%, #2e9d5b 48%, #0f4a28 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#ffffff;font-weight:700;font-size:20px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:1px;font-size:11px"><span style="color:rgba(255,255,255,0.9)">MILLIONAIRE</span><span style="color:#00ADB5">FOR LIFE</span></span></div>`;
      const money = `<div style="text-align:center;line-height:1.35"><div style="color:#00ADB5;font-size:12px;letter-spacing:1px">TOP PRIZE</div><div style="color:rgba(255,255,255,0.8);font-size:24px;white-space:nowrap">$1M</div><div style="color:rgba(255,255,255,0.8);font-size:12px;white-space:nowrap">a year for life</div></div>`;
      const parts = st('sensor.millionaire_for_life_prev_numbers').split('+');
      const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
      const special = (parts[1] || '').trim();
      const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
      const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 24, 11)).join('') + (special ? ball(special, '#8fe3b0', '#2e9d5b', '#0f4a28', '#ffffff', 24, 11) : '');
      const row = (a, b) => `<div style="display:flex;justify-content:space-between"><span>${a}</span><span>${b}</span></div>`;
      const nums = `<div style="display:grid;grid-template-columns:repeat(3,24px);justify-content:center;gap:2px">${balls}</div><div style="color:#B8C7D3;font-size:12px;margin-top:8px;line-height:1.5">${row('Drawn', st('sensor.millionaire_for_life_prev_draw'))}${row('Next draw', st('sensor.millionaire_for_life_next_draw'))}</div>`;
      return `<div style="width:100%">${head}${sep}${money}${sep}${nums}</div>`;
    ]]]
styles:
  grid:
  - grid-template-areas: '"c"'
  - grid-template-columns: 1fr
  - grid-template-rows: 1fr
  custom_fields:
    c:
    - grid-area: c
    - align-self: start
  card:
  - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
  - border-radius: 16px
  - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
  - padding: 15px
  - box-sizing: border-box
  - overflow: hidden
  - position: relative
```

</details>

<details>
<summary>Combined single card, Powerball: Larger screen</summary>

```yaml
type: custom:button-card
entity: sensor.powerball_jackpot_current
show_icon: false
show_name: false
show_state: false
show_label: false
tap_action:
  action: more-info
hold_action:
  action: none
custom_fields:
  c: |-
    [[[
      const st = id => (states[id] ? states[id].state : '');
      const sep = `<div style="height:1px;background:rgba(255,255,255,0.08);margin:14px 0"></div>`;
      const head = `<div style="display:flex;align-items:center;justify-content:center;gap:14px"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #ff8a80 0%, #c9302c 48%, #6e1210 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#ffffff;font-weight:700;font-size:30px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:2px;font-size:21px"><span style="color:rgba(255,255,255,0.9)">POWER</span><span style="color:#00ADB5">BALL</span></span></div>`;
      const money = `<div style="text-align:center;line-height:1.35"><div style="color:#00ADB5;font-size:16px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:32px;white-space:nowrap">${st('sensor.powerball_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:14px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.powerball_cash_value_current_abbr')}</span></div></div>`;
      const parts = st('sensor.powerball_prev_numbers').split('+');
      const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
      const special = (parts[1] || '').trim();
      const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
      const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 32, 14)).join('') + (special ? ball(special, '#ff8a80', '#c9302c', '#6e1210', '#ffffff', 32, 14) : '');
      const row = (a, b) => `<div style="display:flex;justify-content:space-between"><span>${a}</span><span>${b}</span></div>`;
      const won = st('sensor.powerball_prev_won');
      const nums = `<div style="display:grid;grid-template-columns:repeat(3,32px);justify-content:center;gap:4px">${balls}</div><div style="color:#B8C7D3;font-size:16px;margin-top:12px;line-height:1.5">${row('Drawn', st('sensor.powerball_prev_draw'))}${row('Next draw', st('sensor.powerball_next_draw'))}${row('Last win', ['', 'unknown', 'unavailable'].includes(won) ? 'UNK' : won)}</div>`;
      const v = Number(st('sensor.powerball_jackpot_current'));
      const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
      const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
      const bar = `<div style="position:relative;height:14px;background:#1d2124;border-radius:7px"><div style="width:${pct}%;height:14px;background:#00ADB5;border-radius:7px;${flash}"></div><div style="position:absolute;left:50%;top:-4px;width:3px;height:22px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:18px;margin-top:6px;font-size:14px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div>`;
      return `<div style="width:100%">${head}${sep}${money}${sep}${nums}${sep}${bar}</div>`;
    ]]]
styles:
  grid:
  - grid-template-areas: '"c"'
  - grid-template-columns: 1fr
  - grid-template-rows: 1fr
  custom_fields:
    c:
    - grid-area: c
    - align-self: start
  card:
  - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
  - border-radius: 16px
  - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
  - padding: 15px
  - box-sizing: border-box
  - overflow: hidden
  - position: relative
extra_styles: |
  @keyframes lottoflash {
    0%, 100% { opacity: 1; }
    50% { opacity: 0; }
  }
```

</details>

<details>
<summary>Combined single card, Mega Millions: Larger screen</summary>

```yaml
type: custom:button-card
entity: sensor.mega_millions_jackpot_current
show_icon: false
show_name: false
show_state: false
show_label: false
tap_action:
  action: more-info
hold_action:
  action: none
custom_fields:
  c: |-
    [[[
      const st = id => (states[id] ? states[id].state : '');
      const sep = `<div style="height:1px;background:rgba(255,255,255,0.08);margin:14px 0"></div>`;
      const head = `<div style="display:flex;align-items:center;justify-content:center;gap:14px"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #ffe08a 0%, #d9a21b 48%, #7a5600 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#2b1d00;font-weight:700;font-size:30px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:2px;font-size:21px"><span style="color:rgba(255,255,255,0.9)">MEGA</span><span style="color:#00ADB5">MILLIONS</span></span></div>`;
      const money = `<div style="text-align:center;line-height:1.35"><div style="color:#00ADB5;font-size:16px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:32px;white-space:nowrap">${st('sensor.mega_millions_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:14px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.mega_millions_cash_value_current_abbr')}</span></div></div>`;
      const parts = st('sensor.mega_millions_prev_numbers').split('+');
      const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
      const special = (parts[1] || '').trim();
      const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
      const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 32, 14)).join('') + (special ? ball(special, '#ffe08a', '#d9a21b', '#7a5600', '#2b1d00', 32, 14) : '');
      const row = (a, b) => `<div style="display:flex;justify-content:space-between"><span>${a}</span><span>${b}</span></div>`;
      const won = st('sensor.mega_millions_prev_won');
      const nums = `<div style="display:grid;grid-template-columns:repeat(3,32px);justify-content:center;gap:4px">${balls}</div><div style="color:#B8C7D3;font-size:16px;margin-top:12px;line-height:1.5">${row('Drawn', st('sensor.mega_millions_prev_draw'))}${row('Next draw', st('sensor.mega_millions_next_draw'))}${row('Last win', ['', 'unknown', 'unavailable'].includes(won) ? 'UNK' : won)}</div>`;
      const v = Number(st('sensor.mega_millions_jackpot_current'));
      const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
      const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
      const bar = `<div style="position:relative;height:14px;background:#1d2124;border-radius:7px"><div style="width:${pct}%;height:14px;background:#00ADB5;border-radius:7px;${flash}"></div><div style="position:absolute;left:50%;top:-4px;width:3px;height:22px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:18px;margin-top:6px;font-size:14px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div>`;
      return `<div style="width:100%">${head}${sep}${money}${sep}${nums}${sep}${bar}</div>`;
    ]]]
styles:
  grid:
  - grid-template-areas: '"c"'
  - grid-template-columns: 1fr
  - grid-template-rows: 1fr
  custom_fields:
    c:
    - grid-area: c
    - align-self: start
  card:
  - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
  - border-radius: 16px
  - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
  - padding: 15px
  - box-sizing: border-box
  - overflow: hidden
  - position: relative
extra_styles: |
  @keyframes lottoflash {
    0%, 100% { opacity: 1; }
    50% { opacity: 0; }
  }
```

</details>

<details>
<summary>Combined single card, Millionaire for Life: Larger screen</summary>

```yaml
type: custom:button-card
entity: sensor.millionaire_for_life_prev_numbers
show_icon: false
show_name: false
show_state: false
show_label: false
tap_action:
  action: more-info
hold_action:
  action: none
custom_fields:
  c: |-
    [[[
      const st = id => (states[id] ? states[id].state : '');
      const sep = `<div style="height:1px;background:rgba(255,255,255,0.08);margin:14px 0"></div>`;
      const head = `<div style="display:flex;align-items:center;justify-content:center;gap:14px"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #8fe3b0 0%, #2e9d5b 48%, #0f4a28 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#ffffff;font-weight:700;font-size:30px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:1px;font-size:16px"><span style="color:rgba(255,255,255,0.9)">MILLIONAIRE</span><span style="color:#00ADB5">FOR LIFE</span></span></div>`;
      const money = `<div style="text-align:center;line-height:1.35"><div style="color:#00ADB5;font-size:16px;letter-spacing:1px">TOP PRIZE</div><div style="color:rgba(255,255,255,0.8);font-size:32px;white-space:nowrap">$1M</div><div style="color:rgba(255,255,255,0.8);font-size:14px;white-space:nowrap">a year for life</div></div>`;
      const parts = st('sensor.millionaire_for_life_prev_numbers').split('+');
      const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
      const special = (parts[1] || '').trim();
      const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
      const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 32, 14)).join('') + (special ? ball(special, '#8fe3b0', '#2e9d5b', '#0f4a28', '#ffffff', 32, 14) : '');
      const row = (a, b) => `<div style="display:flex;justify-content:space-between"><span>${a}</span><span>${b}</span></div>`;
      const nums = `<div style="display:grid;grid-template-columns:repeat(3,32px);justify-content:center;gap:4px">${balls}</div><div style="color:#B8C7D3;font-size:16px;margin-top:12px;line-height:1.5">${row('Drawn', st('sensor.millionaire_for_life_prev_draw'))}${row('Next draw', st('sensor.millionaire_for_life_next_draw'))}</div>`;
      return `<div style="width:100%">${head}${sep}${money}${sep}${nums}</div>`;
    ]]]
styles:
  grid:
  - grid-template-areas: '"c"'
  - grid-template-columns: 1fr
  - grid-template-rows: 1fr
  custom_fields:
    c:
    - grid-area: c
    - align-self: start
  card:
  - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
  - border-radius: 16px
  - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
  - padding: 15px
  - box-sizing: border-box
  - overflow: hidden
  - position: relative
```

</details>

### Multiple cards in a vertical stack

Powerball and Mega Millions side by side in four rows: header, jackpot, numbers and dates, and the jackpot progress bar.

![Multiple cards in a vertical stack](media/multiple_stack_cards.png)

<details>
<summary>Multiple cards in a vertical stack: Phone (small screen)</summary>

```yaml
type: vertical-stack
cards:
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          return `<div style="display:flex;align-items:center;justify-content:center;gap:10px;width:100%"><span style="flex:none;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #ff8a80 0%, #c9302c 48%, #6e1210 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#ffffff;font-weight:700;font-size:20px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:2px;font-size:15px"><span style="color:rgba(255,255,255,0.9)">POWER</span><span style="color:#00ADB5">BALL</span></span></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 90px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          return `<div style="display:flex;align-items:center;justify-content:center;gap:10px;width:100%"><span style="flex:none;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #ffe08a 0%, #d9a21b 48%, #7a5600 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#2b1d00;font-weight:700;font-size:20px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:2px;font-size:15px"><span style="color:rgba(255,255,255,0.9)">MEGA</span><span style="color:#00ADB5">MILLIONS</span></span></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 90px
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          return `<div style="text-align:center;line-height:1.4"><div style="color:#00ADB5;font-size:12px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:24px;white-space:nowrap">${st('sensor.powerball_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:12px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.powerball_cash_value_current_abbr')}</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 106px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          return `<div style="text-align:center;line-height:1.4"><div style="color:#00ADB5;font-size:12px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:24px;white-space:nowrap">${st('sensor.mega_millions_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:12px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.mega_millions_cash_value_current_abbr')}</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 106px
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_prev_numbers
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          const parts = st('sensor.powerball_prev_numbers').split('+');
          const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
          const special = (parts[1] || '').trim();
          const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
          const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 24, 11)).join('') + (special ? ball(special, '#ff8a80', '#c9302c', '#6e1210', '#ffffff', 24, 11) : '');
          return `<div style="width:100%"><div style="display:grid;grid-template-columns:repeat(3,24px);justify-content:center;gap:2px">${balls}</div><div style="color:#B8C7D3;font-size:12px;margin-top:8px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>Drawn</span><span>${st('sensor.powerball_prev_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Next draw</span><span>${st('sensor.powerball_next_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Last win</span><span>${['', 'unknown', 'unavailable'].includes(st('sensor.powerball_prev_won')) ? 'UNK' : st('sensor.powerball_prev_won')}</span></div></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_prev_numbers
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          const parts = st('sensor.mega_millions_prev_numbers').split('+');
          const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
          const special = (parts[1] || '').trim();
          const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
          const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 24, 11)).join('') + (special ? ball(special, '#ffe08a', '#d9a21b', '#7a5600', '#2b1d00', 24, 11) : '');
          return `<div style="width:100%"><div style="display:grid;grid-template-columns:repeat(3,24px);justify-content:center;gap:2px">${balls}</div><div style="color:#B8C7D3;font-size:12px;margin-top:8px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>Drawn</span><span>${st('sensor.mega_millions_prev_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Next draw</span><span>${st('sensor.mega_millions_next_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Last win</span><span>${['', 'unknown', 'unavailable'].includes(st('sensor.mega_millions_prev_won')) ? 'UNK' : st('sensor.mega_millions_prev_won')}</span></div></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    extra_styles: |
      @keyframes lottoflash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
      }
    custom_fields:
      c: |-
        [[[
          const v = Number(states['sensor.powerball_jackpot_current'] ? states['sensor.powerball_jackpot_current'].state : NaN);
          const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
          const fill = '#00ADB5';
          const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
          return `<div style="width:100%"><div style="position:relative;height:10px;background:#1d2124;border-radius:5px"><div style="width:${pct}%;height:10px;background:${fill};border-radius:5px;${flash}"></div><div style="position:absolute;left:50%;top:-3px;width:2px;height:16px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:14px;margin-top:6px;font-size:11px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 70px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    extra_styles: |
      @keyframes lottoflash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
      }
    custom_fields:
      c: |-
        [[[
          const v = Number(states['sensor.mega_millions_jackpot_current'] ? states['sensor.mega_millions_jackpot_current'].state : NaN);
          const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
          const fill = '#00ADB5';
          const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
          return `<div style="width:100%"><div style="position:relative;height:10px;background:#1d2124;border-radius:5px"><div style="width:${pct}%;height:10px;background:${fill};border-radius:5px;${flash}"></div><div style="position:absolute;left:50%;top:-3px;width:2px;height:16px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:14px;margin-top:6px;font-size:11px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 70px
      - overflow: hidden
      - position: relative
```

</details>

<details>
<summary>Multiple cards in a vertical stack: Larger screen</summary>

```yaml
type: vertical-stack
cards:
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          return `<div style="display:flex;align-items:center;justify-content:center;gap:14px;width:100%"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #ff8a80 0%, #c9302c 48%, #6e1210 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#ffffff;font-weight:700;font-size:30px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:2px;font-size:21px"><span style="color:rgba(255,255,255,0.9)">POWER</span><span style="color:#00ADB5">BALL</span></span></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 120px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          return `<div style="display:flex;align-items:center;justify-content:center;gap:14px;width:100%"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:radial-gradient(circle at 32% 28%, #ffe08a 0%, #d9a21b 48%, #7a5600 100%);box-shadow:0 3px 6px rgba(0,0,0,0.6), inset -2px -3px 6px rgba(0,0,0,0.35);color:#2b1d00;font-weight:700;font-size:30px;display:inline-flex;align-items:center;justify-content:center">$</span><span style="display:flex;flex-direction:column;line-height:1.05;text-align:left;font-weight:700;letter-spacing:2px;font-size:21px"><span style="color:rgba(255,255,255,0.9)">MEGA</span><span style="color:#00ADB5">MILLIONS</span></span></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 120px
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          return `<div style="text-align:center;line-height:1.3"><div style="color:#00ADB5;font-size:16px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:32px;white-space:nowrap">${st('sensor.powerball_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:14px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.powerball_cash_value_current_abbr')}</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 122px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          return `<div style="text-align:center;line-height:1.3"><div style="color:#00ADB5;font-size:16px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:32px;white-space:nowrap">${st('sensor.mega_millions_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:14px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.mega_millions_cash_value_current_abbr')}</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 122px
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_prev_numbers
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          const parts = st('sensor.powerball_prev_numbers').split('+');
          const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
          const special = (parts[1] || '').trim();
          const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
          const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 32, 14)).join('') + (special ? ball(special, '#ff8a80', '#c9302c', '#6e1210', '#ffffff', 32, 14) : '');
          return `<div style="width:100%"><div style="display:grid;grid-template-columns:repeat(3,32px);justify-content:center;gap:4px">${balls}</div><div style="color:#B8C7D3;font-size:16px;margin-top:10px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>Drawn</span><span>${st('sensor.powerball_prev_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Next draw</span><span>${st('sensor.powerball_next_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Last win</span><span>${['', 'unknown', 'unavailable'].includes(st('sensor.powerball_prev_won')) ? 'UNK' : st('sensor.powerball_prev_won')}</span></div></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_prev_numbers
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          const parts = st('sensor.mega_millions_prev_numbers').split('+');
          const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
          const special = (parts[1] || '').trim();
          const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
          const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 32, 14)).join('') + (special ? ball(special, '#ffe08a', '#d9a21b', '#7a5600', '#2b1d00', 32, 14) : '');
          return `<div style="width:100%"><div style="display:grid;grid-template-columns:repeat(3,32px);justify-content:center;gap:4px">${balls}</div><div style="color:#B8C7D3;font-size:16px;margin-top:10px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>Drawn</span><span>${st('sensor.mega_millions_prev_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Next draw</span><span>${st('sensor.mega_millions_next_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Last win</span><span>${['', 'unknown', 'unavailable'].includes(st('sensor.mega_millions_prev_won')) ? 'UNK' : st('sensor.mega_millions_prev_won')}</span></div></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    extra_styles: |
      @keyframes lottoflash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
      }
    custom_fields:
      c: |-
        [[[
          const v = Number(states['sensor.powerball_jackpot_current'] ? states['sensor.powerball_jackpot_current'].state : NaN);
          const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
          const fill = '#00ADB5';
          const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
          return `<div style="width:100%"><div style="position:relative;height:14px;background:#1d2124;border-radius:7px"><div style="width:${pct}%;height:14px;background:${fill};border-radius:7px;${flash}"></div><div style="position:absolute;left:50%;top:-4px;width:3px;height:22px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:18px;margin-top:8px;font-size:14px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 90px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    extra_styles: |
      @keyframes lottoflash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
      }
    custom_fields:
      c: |-
        [[[
          const v = Number(states['sensor.mega_millions_jackpot_current'] ? states['sensor.mega_millions_jackpot_current'].state : NaN);
          const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
          const fill = '#00ADB5';
          const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
          return `<div style="width:100%"><div style="position:relative;height:14px;background:#1d2124;border-radius:7px"><div style="width:${pct}%;height:14px;background:${fill};border-radius:7px;${flash}"></div><div style="position:absolute;left:50%;top:-4px;width:3px;height:22px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:18px;margin-top:8px;font-size:14px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 90px
      - overflow: hidden
      - position: relative
```

</details>

### Multiple cards in a vertical stack with the real logos (optional)

The Powerball and Mega Millions logos are trademarked. That means we need permission to use them. We have asked for permission, and we are waiting to hear back. Until then, we can't give you the logos.

But you can add them yourself, just for your own dashboard. Right now this is the only legal way to get the real logos on these cards:

1. Find a **transparent PNG** of the Powerball logo and of the Mega Millions logo on the web, and download them. **Any size works**, because the cards resize the logos to fit. Just don't use a tiny one, or it will look blurry. About **600 × 200 pixels** is a good size.
2. In your Home Assistant config folder, open the **www** folder. If there isn't one, make it. To get to your config folder, use the **File editor** add-on, the **Studio Code Server** add-on, or SSH. (Newer versions of Home Assistant call add-ons "apps".)
3. Inside **www**, make a new folder called **lotto_icons**.
4. Put the two logos in **lotto_icons** and name them exactly:
   - `powerball.png`
   - `megamillions.png`
5. If you just made the **www** folder, restart Home Assistant.
6. Copy one of the two **Multiple cards in a vertical stack with logos** cards below and paste it into a Manual card. Your logos show in the **top row** of the card. You don't need to change anything in the code: these cards already look for `powerball.png` and `megamillions.png` in your `lotto_icons` folder.

The cards find the pictures at `/local/lotto_icons/`. That's just Home Assistant's web address for the `www/lotto_icons` folder.

**Your own logos go in the top row of the multiple cards in a vertical stack listed below, NOT the combined single cards.**

<details>
<summary>Multiple cards in a vertical stack with logos: Phone (small screen)</summary>

```yaml
type: vertical-stack
cards:
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          return `<img src="/local/lotto_icons/powerball.png" style="display:block;width:100%;height:60px;object-fit:contain;filter:drop-shadow(-2px -2px 0 rgba(0,0,0,0.65)) drop-shadow(2px 2px 0 rgba(255,255,255,0.35));">`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 90px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          return `<img src="/local/lotto_icons/megamillions.png" style="display:block;width:100%;height:60px;object-fit:contain;filter:drop-shadow(-2px -2px 0 rgba(0,0,0,0.65)) drop-shadow(2px 2px 0 rgba(255,255,255,0.35));">`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 90px
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          return `<div style="text-align:center;line-height:1.4"><div style="color:#00ADB5;font-size:12px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:24px;white-space:nowrap">${st('sensor.powerball_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:12px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.powerball_cash_value_current_abbr')}</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 106px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          return `<div style="text-align:center;line-height:1.4"><div style="color:#00ADB5;font-size:12px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:24px;white-space:nowrap">${st('sensor.mega_millions_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:12px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.mega_millions_cash_value_current_abbr')}</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 106px
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_prev_numbers
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          const parts = st('sensor.powerball_prev_numbers').split('+');
          const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
          const special = (parts[1] || '').trim();
          const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
          const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 24, 11)).join('') + (special ? ball(special, '#ff8a80', '#c9302c', '#6e1210', '#ffffff', 24, 11) : '');
          return `<div style="width:100%"><div style="display:grid;grid-template-columns:repeat(3,24px);justify-content:center;gap:2px">${balls}</div><div style="color:#B8C7D3;font-size:12px;margin-top:8px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>Drawn</span><span>${st('sensor.powerball_prev_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Next draw</span><span>${st('sensor.powerball_next_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Last win</span><span>${['', 'unknown', 'unavailable'].includes(st('sensor.powerball_prev_won')) ? 'UNK' : st('sensor.powerball_prev_won')}</span></div></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_prev_numbers
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          const parts = st('sensor.mega_millions_prev_numbers').split('+');
          const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
          const special = (parts[1] || '').trim();
          const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
          const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 24, 11)).join('') + (special ? ball(special, '#ffe08a', '#d9a21b', '#7a5600', '#2b1d00', 24, 11) : '');
          return `<div style="width:100%"><div style="display:grid;grid-template-columns:repeat(3,24px);justify-content:center;gap:2px">${balls}</div><div style="color:#B8C7D3;font-size:12px;margin-top:8px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>Drawn</span><span>${st('sensor.mega_millions_prev_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Next draw</span><span>${st('sensor.mega_millions_next_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Last win</span><span>${['', 'unknown', 'unavailable'].includes(st('sensor.mega_millions_prev_won')) ? 'UNK' : st('sensor.mega_millions_prev_won')}</span></div></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    extra_styles: |
      @keyframes lottoflash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
      }
    custom_fields:
      c: |-
        [[[
          const v = Number(states['sensor.powerball_jackpot_current'] ? states['sensor.powerball_jackpot_current'].state : NaN);
          const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
          const fill = '#00ADB5';
          const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
          return `<div style="width:100%"><div style="position:relative;height:10px;background:#1d2124;border-radius:5px"><div style="width:${pct}%;height:10px;background:${fill};border-radius:5px;${flash}"></div><div style="position:absolute;left:50%;top:-3px;width:2px;height:16px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:14px;margin-top:6px;font-size:11px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 70px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    extra_styles: |
      @keyframes lottoflash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
      }
    custom_fields:
      c: |-
        [[[
          const v = Number(states['sensor.mega_millions_jackpot_current'] ? states['sensor.mega_millions_jackpot_current'].state : NaN);
          const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
          const fill = '#00ADB5';
          const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
          return `<div style="width:100%"><div style="position:relative;height:10px;background:#1d2124;border-radius:5px"><div style="width:${pct}%;height:10px;background:${fill};border-radius:5px;${flash}"></div><div style="position:absolute;left:50%;top:-3px;width:2px;height:16px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:14px;margin-top:6px;font-size:11px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 70px
      - overflow: hidden
      - position: relative
```

</details>

<details>
<summary>Multiple cards in a vertical stack with logos: Larger screen</summary>

```yaml
type: vertical-stack
cards:
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          return `<img src="/local/lotto_icons/powerball.png" style="display:block;width:100%;height:90px;object-fit:contain;filter:drop-shadow(-2px -2px 0 rgba(0,0,0,0.65)) drop-shadow(2px 2px 0 rgba(255,255,255,0.35));">`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 120px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          return `<img src="/local/lotto_icons/megamillions.png" style="display:block;width:100%;height:90px;object-fit:contain;filter:drop-shadow(-2px -2px 0 rgba(0,0,0,0.65)) drop-shadow(2px 2px 0 rgba(255,255,255,0.35));">`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 120px
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          return `<div style="text-align:center;line-height:1.3"><div style="color:#00ADB5;font-size:16px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:32px;white-space:nowrap">${st('sensor.powerball_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:14px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.powerball_cash_value_current_abbr')}</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 122px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current_abbr
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          return `<div style="text-align:center;line-height:1.3"><div style="color:#00ADB5;font-size:16px;letter-spacing:1px">JACKPOT</div><div style="color:rgba(255,255,255,0.8);font-size:32px;white-space:nowrap">${st('sensor.mega_millions_jackpot_current_abbr')}</div><div style="color:rgba(255,255,255,0.8);font-size:14px"><span style="white-space:nowrap">CASH:</span> <span style="white-space:nowrap">${st('sensor.mega_millions_cash_value_current_abbr')}</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 122px
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_prev_numbers
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          const parts = st('sensor.powerball_prev_numbers').split('+');
          const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
          const special = (parts[1] || '').trim();
          const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
          const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 32, 14)).join('') + (special ? ball(special, '#ff8a80', '#c9302c', '#6e1210', '#ffffff', 32, 14) : '');
          return `<div style="width:100%"><div style="display:grid;grid-template-columns:repeat(3,32px);justify-content:center;gap:4px">${balls}</div><div style="color:#B8C7D3;font-size:16px;margin-top:10px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>Drawn</span><span>${st('sensor.powerball_prev_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Next draw</span><span>${st('sensor.powerball_next_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Last win</span><span>${['', 'unknown', 'unavailable'].includes(st('sensor.powerball_prev_won')) ? 'UNK' : st('sensor.powerball_prev_won')}</span></div></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_prev_numbers
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    custom_fields:
      c: |-
        [[[
          const st = id => (states[id] ? states[id].state : '');
          const parts = st('sensor.mega_millions_prev_numbers').split('+');
          const whites = parts[0].split(',').map(n => n.trim()).filter(n => n);
          const special = (parts[1] || '').trim();
          const ball = (n, light, mid, dark, col, sz, fs) => `<span style="width:${sz}px;height:${sz}px;justify-self:center;align-self:center;border-radius:50%;background:radial-gradient(circle at 32% 28%, ${light} 0%, ${mid} 45%, ${dark} 100%);box-shadow:0 2px 4px rgba(0,0,0,0.55), inset -2px -3px 5px rgba(0,0,0,0.30);color:${col};font-weight:700;font-size:${fs}px;text-shadow:${col === '#ffffff' ? '0 1px 1px rgba(0,0,0,0.5)' : 'none'};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box">${n}</span>`;
          const balls = whites.map(n => ball(n, '#e9edf0', '#c9cfd5', '#7d8790', '#1d2124', 32, 14)).join('') + (special ? ball(special, '#ffe08a', '#d9a21b', '#7a5600', '#2b1d00', 32, 14) : '');
          return `<div style="width:100%"><div style="display:grid;grid-template-columns:repeat(3,32px);justify-content:center;gap:4px">${balls}</div><div style="color:#B8C7D3;font-size:16px;margin-top:10px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>Drawn</span><span>${st('sensor.mega_millions_prev_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Next draw</span><span>${st('sensor.mega_millions_next_draw')}</span></div><div style="display:flex;justify-content:space-between"><span>Last win</span><span>${['', 'unknown', 'unavailable'].includes(st('sensor.mega_millions_prev_won')) ? 'UNK' : st('sensor.mega_millions_prev_won')}</span></div></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - overflow: hidden
      - position: relative
- type: horizontal-stack
  cards:
  - type: custom:button-card
    entity: sensor.powerball_jackpot_current
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    extra_styles: |
      @keyframes lottoflash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
      }
    custom_fields:
      c: |-
        [[[
          const v = Number(states['sensor.powerball_jackpot_current'] ? states['sensor.powerball_jackpot_current'].state : NaN);
          const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
          const fill = '#00ADB5';
          const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
          return `<div style="width:100%"><div style="position:relative;height:14px;background:#1d2124;border-radius:7px"><div style="width:${pct}%;height:14px;background:${fill};border-radius:7px;${flash}"></div><div style="position:absolute;left:50%;top:-4px;width:3px;height:22px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:18px;margin-top:8px;font-size:14px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 90px
      - overflow: hidden
      - position: relative
  - type: custom:button-card
    entity: sensor.mega_millions_jackpot_current
    show_icon: false
    show_name: false
    show_state: false
    show_label: false
    tap_action:
      action: more-info
    hold_action:
      action: none
    extra_styles: |
      @keyframes lottoflash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
      }
    custom_fields:
      c: |-
        [[[
          const v = Number(states['sensor.mega_millions_jackpot_current'] ? states['sensor.mega_millions_jackpot_current'].state : NaN);
          const pct = isNaN(v) ? 0 : Math.min(v / 1000000000, 1) * 100;
          const fill = '#00ADB5';
          const flash = v > 1000000000 ? 'animation:lottoflash 1s ease-in-out infinite;' : '';
          return `<div style="width:100%"><div style="position:relative;height:14px;background:#1d2124;border-radius:7px"><div style="width:${pct}%;height:14px;background:${fill};border-radius:7px;${flash}"></div><div style="position:absolute;left:50%;top:-4px;width:3px;height:22px;background:rgba(255,255,255,0.8)"></div></div><div style="position:relative;height:18px;margin-top:8px;font-size:14px;color:#B8C7D3"><span style="position:absolute;left:50%;transform:translateX(-50%)">500M</span><span style="position:absolute;right:0">1B</span></div></div>`;
        ]]]
    styles:
      grid:
      - grid-template-areas: '"c"'
      - grid-template-columns: 1fr
      - grid-template-rows: 1fr
      custom_fields:
        c:
        - grid-area: c
        - align-self: center
      card:
      - background: 'linear-gradient(180deg, #2C3F4F 0%, #243442 45%, #0F1C28 100%)'
      - border-radius: 16px
      - box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.65), inset 3px 0 5px -2px rgba(150, 185, 210, 0.50), inset 0 3px 4px -1px rgba(150, 185, 210, 0.55)
      - padding: 15px
      - box-sizing: border-box
      - height: 90px
      - overflow: hidden
      - position: relative
```

</details>

## Where the data comes from

Data comes from the New York Lottery's public website. Powerball, Mega Millions and Millionaire for Life results are the same in every state that sells them. The integration sends the header `User-Agent: Mozilla/5.0 (compatible; HomeAssistant/<version>)`. The NY Lottery feed did not respond to requests without this header in testing, so the integration identifies itself as Home Assistant.

This project is not affiliated with or endorsed by the New York Lottery, Powerball, Mega Millions, Millionaire for Life or any lottery.

Powerball® is a registered trademark of the Multi-State Lottery Association. Millionaire for Life is a trademark of the Multi-State Lottery Association. Mega Millions® is a registered trademark of its owners. The names are used only to identify the games. No lottery logos are included.

Requests to the lottery trademark owners for permission to use the official game logos in this integration are in process. The cards will be updated with the actual logos once their use is legally allowed and approved.

## FAQ

**Why not my state's lottery or other games?**

Lotto Tracker US covers Powerball, Mega Millions and Millionaire for Life only. Those are the multi-state games with a free, stable data source. Other lotteries, including state games such as Daily 4, are outside the scope of this integration because there is no free, reliable feed for them. If a free official feed becomes available, we will reconsider.

## License

MIT. See [LICENSE](LICENSE).
