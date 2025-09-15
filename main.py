from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# ----------------------
# Configurazione FastAPI
# ----------------------
app = FastAPI()

# Permessi CORS per il frontend Vue 3
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------
# Configurazione Database MySQL
# ----------------------
DATABASE_URL = "mysql+mysqlconnector://root:Johison06#@127.0.0.1:3306/investimenti_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Modello SQLAlchemy per gli investimenti
class Portfolio(Base):
    __tablename__ = "portfolio"
    id = Column(Integer, primary_key=True, index=True)
    etf = Column(Float)
    crypto = Column(Float)
    bonds = Column(Float)
    stocks = Column(Float)
    cash = Column(Float)

# Creazione tabelle se non esistono
Base.metadata.create_all(bind=engine)

# Dipendenza per sessione DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ----------------------
# Pydantic schema
# ----------------------
class Investment(BaseModel):
    etf: float
    crypto: float
    bonds: float
    stocks: float
    cash: float

# ----------------------
# Endpoint FastAPI
# ----------------------

@app.post("/investments")
def save_investment(data: Investment, db: Session = Depends(get_db)):
    """Salva un nuovo portafoglio nel database"""
    portfolio = Portfolio(
        etf=data.etf,
        crypto=data.crypto,
        bonds=data.bonds,
        stocks=data.stocks,
        cash=data.cash
    )
    db.add(portfolio)
    db.commit()
    db.refresh(portfolio)
    return {"status": "saved", "portfolio": data}

@app.get("/chart-data")
def get_chart_data(db: Session = Depends(get_db)):
    """Restituisce l’ultimo portafoglio salvato per il grafico"""
    portfolio = db.query(Portfolio).order_by(Portfolio.id.desc()).first()
    if not portfolio:
        return {"labels": [], "values": []}

    labels = ["ETF", "Crypto", "Obbligazioni", "Azioni", "Contanti"]
    values = [portfolio.etf, portfolio.crypto, portfolio.bonds, portfolio.stocks, portfolio.cash]
    return {"labels": labels, "values": values}
