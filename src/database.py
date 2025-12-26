from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker


DB_URL = "sqlite+aiosqlite:///./zentask.db"

engine = create_async_engine(url=DB_URL, echo = "debug")


"""bind = connect the engine , class = 
where mention the 
local_asyncsession will be asyn or syn, 
expire_on_commit = remove the python object 
from the memory after commit, 
autoflush = insert/update the recent stuff from the python identity 
map before executing any query."""

local_asyncsession = async_sessionmaker(bind=engine, class_ = AsyncSession,expire_on_commit=False,autoflush=True)

async def get_session()->AsyncGenerator[AsyncSession,None]:
      async with local_asyncsession() as session:
                  yield session


        
            


