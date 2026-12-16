from fastapi import FastAPI
app=FastAPI(title='AI')
@app.get('/api/health')
def h(): return {'status':'ok','node':'AI'}
