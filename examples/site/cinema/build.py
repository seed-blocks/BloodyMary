"""Scratch: puts head, style, body and script together."""
import pathlib, sys
S = pathlib.Path("out/cinema/src")
page = pathlib.Path("out/v/head.html").read_text() + "<style>\n" + (S / "s.css").read_text() + "</style>\n</head>\n" + (S / "body.html").read_text() + "\n<script>\n" + (S / "p.js").read_text() + "</script>\n</body>\n</html>\n"
pathlib.Path("out/cinema/site/index.html").write_text(page)
