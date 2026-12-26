import json, re, random, itertools
from pathlib import Path
import pygame
from terminaltexteffects.effects.effect_binarypath import BinaryPath
from terminaltexteffects.effects.effect_decrypt import Decrypt
from terminaltexteffects.effects.effect_errorcorrect import ErrorCorrect
from terminaltexteffects.effects.effect_print import Print

ROOT = Path(__file__).resolve().parent
config = json.loads((ROOT / "config-original.json").read_text(encoding="utf-8"))
art = config["ascii_art"]
pygame.init()
W, H = 960, 540
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("AC Screensaver - Preview (Esc to close)")
clock = pygame.time.Clock()
lines = art.splitlines() or [""]
maxcols = max(1, max(map(len, lines)))
size = max(6, min(20, int((W - 16) / (maxcols * 0.62)), int((H - 16) / (len(lines) * 1.2))))
font = pygame.font.Font(r"C:\Windows\Fonts\consola.ttf", size)
cw, ch = max(1, font.size("M")[0]), max(1, font.get_linesize())
cols, rows = W // cw, H // ch
cache = {}
sgr = re.compile(r"(\x1b\[[0-9;]*m)")

def alive():
	return not any(e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE) for e in pygame.event.get())

def foreground(token, old):
	p = [int(v or 0) for v in token[2:-1].split(";")]
	if 38 in p:
		i = p.index(38)
		if p[i+1:i+2] == [2] and len(p) >= i+5: return tuple(p[i+2:i+5])
	return (230, 230, 230) if 0 in p or 39 in p else old

def draw_frame(frame):
	screen.fill((0, 0, 0))
	x, y, color = 0, 0, (230, 230, 230)
	for part in sgr.split(frame):
		if part.startswith("\x1b["):
			color = foreground(part, color); continue
		for c in part:
			if c == "\n": x = 0; y += 1; continue
			if c == "\r": x = 0; continue
			if c < " ": continue
			if c != " " and x < cols and y < rows:
				key = (c, color)
				if key not in cache: cache[key] = font.render(c, True, color)
				screen.blit(cache[key], (x * cw, y * ch))
			x += 1
	pygame.display.flip()
	if len(cache) > 12000: cache.clear()

logo_lines = (ROOT / "logo.txt").read_text(encoding="utf-8").splitlines()
lf = pygame.font.Font(r"C:\Windows\Fonts\consola.ttf", 10)
lcw, lch = lf.size("M")[0], lf.get_linesize()
lx = (W - max(map(len, logo_lines)) * lcw) // 2
ly = (H - len(logo_lines) * lch) // 2
glyphs = [(x, y, c) for y, line in enumerate(logo_lines) for x, c in enumerate(line) if c != " "]
tiles = {c: lf.render(c, True, (230, 35, 35)) for _, _, c in glyphs}
def show_logo():
	random.shuffle(glyphs)
	start = pygame.time.get_ticks()
	while pygame.time.get_ticks() - start < 6500:
		if not alive(): return False
		count = min(len(glyphs), int(len(glyphs) * (pygame.time.get_ticks() - start) / 3500))
		screen.fill((0, 0, 0))
		for x, y, c in glyphs[:count]:
			screen.blit(tiles[c], (lx + x * lcw, ly + y * lch))
		pygame.display.flip()
		clock.tick(60)
	exit_start = pygame.time.get_ticks()
	noise = [lf.render(c, True, (230, 35, 35)) for c in "01?#/"]
	while pygame.time.get_ticks() - exit_start < 2500:
		if not alive(): return False
		elapsed = pygame.time.get_ticks() - exit_start
		screen.fill((0, 0, 0))
		for i, (x, y, c) in enumerate(glyphs):
			phase = elapsed - i * 1800 / len(glyphs)
			if phase >= 600: continue
			tile = tiles[c] if phase < 0 else noise[(i + elapsed // 80) % len(noise)]
			screen.blit(tile, (lx + x * lcw, ly + y * lch))
		pygame.display.flip()
		clock.tick(60)

	return True

def run():
	if not show_logo(): return
	for cls in itertools.cycle((BinaryPath, Decrypt, ErrorCorrect, Print)):
		effect = cls(art)
		terminal = effect.terminal_config
		terminal.ignore_terminal_dimensions = True
		terminal.canvas_width, terminal.canvas_height = cols, rows
		terminal.anchor_text = "c"
		terminal.frame_rate = 0
		for frame in effect:
			if not alive(): return
			draw_frame(frame)
			clock.tick(60)
		until = pygame.time.get_ticks() + 3000
		while pygame.time.get_ticks() < until:
			if not alive(): return
			clock.tick(60)
		if not show_logo(): return

try:
	run()
finally:
	pygame.quit()

