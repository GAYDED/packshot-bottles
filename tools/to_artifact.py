"""Turn the hosted page (index.html) back into the claude.ai artifact form: page content without <html>/<head>/<body>.

Usage: python3 tools/to_artifact.py index.html OUT.html
"""
import sys

src, out = sys.argv[1], sys.argv[2]
doc = open(src, encoding="utf-8").read()
head_start = doc.index("</style>") + len("</style>\n")      # skip the small reset added for own hosting
head_end = doc.index("\n</head>\n<body>")
body_start = head_end + len("\n</head>\n<body>")
body_end = doc.rindex("\n</body>\n</html>")
open(out, "w", encoding="utf-8").write(doc[head_start:head_end] + doc[body_start:body_end])
print("wrote", out)
