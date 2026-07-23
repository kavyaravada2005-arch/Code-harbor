from bs4 import BeautifulSoup
html = """
<html>
<body>
<h1>hi everyone this is webscraping class </h1>
</body>
</html>
"""
s = BeautifulSoup(html, "html.parser")
print(s.h1.text)
