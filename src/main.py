from fastapi import FastAPI
from fastapi.responses import FileResponse
from src.db import Session
import src.queries as queries

app = FastAPI()

@app.get("/")
async def index():
    return FileResponse("src/html/index.html")

@app.get("/api/orders")
async def get_orders(start: int, length: int, sort: str = "",
                     search: str = ""):
    data_query = queries.paginated_orders(start, length, sort, search)
    total_query = queries.total_orders(search)

    async with Session() as session:
        orders = await session.stream(data_query)
        print(orders)
        data = [{**o[0].to_dict(), 'total': o[1]} async for o in orders]
        return {
            "data": data,
            "total": await session.scalar(total_query)
        }