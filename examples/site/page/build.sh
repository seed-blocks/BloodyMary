mkdir -p out/page/site/media; (cat out/page/head.html; echo "<style>"; cat out/page/s.css; echo "</style>"; echo "</head>"; cat out/page/body.html; echo "<script>"; cat out/page/p.js; echo "</script>"; echo "</body>"; echo "</html>") > out/page/site/index.html
cp -R site/fonts out/page/site/; cp site/media/hero* out/page/site/media/; cp site/_headers site/404.html site/llms.txt out/page/site/
