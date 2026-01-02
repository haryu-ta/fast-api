from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session


DATABASE_URL = "sqlite:///./database.db"


engine = create_engine(
    DATABASE_URL,
    # check_same_thread=False: SQLiteで複数スレッドからアクセス可能にする（FastAPIで必要）
    connect_args={"check_same_thread": False},
)


# セッションローカルの作成
# autocommit=False: 明示的にコミットが必要
# autoflush=False: 自動的にSQLを実行しない
# bind=engine: 上で作成したengineに紐付け
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# すべてのモデルクラス（テーブル定義）の基底クラス
Base = declarative_base()


# データベースセッションを取得するための依存関係
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
