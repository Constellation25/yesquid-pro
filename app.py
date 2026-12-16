from fastapi import FastAPI
app=FastAPI(title='yesquid-pro')
@app.get('/api/health')
def h(): return {'status':'ok','node':'yesquid-pro'}
