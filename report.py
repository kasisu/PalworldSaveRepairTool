def generate(result,path):
    html=f"""<html><body>
<h1>Palworld Save Repair Report</h1>
<pre>{result}</pre>
</body></html>"""
    open(path,"w",encoding="utf-8").write(html)
