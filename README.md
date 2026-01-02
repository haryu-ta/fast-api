# セットアップ

1. 仮想環境作成
    ```
    /opt/homebrew/bin/python3.14 -m venv fastapi
    ```
2. 依存モジュール
    ```
    pip install fastapi
    pip install "uvicorn[standard]"
    ```
3. 実行
    ```
    uvicorn app.main:app --reload
    ```
4. ドキュメントの確認
    ```
    http://localhost:8000/docs
    ```

## DBセットアップ

1. ORMのインストール
    ```
    pip install sqlalchemy alembic
    ```

2. database.pyの作成
3. models.pyの作成
4. Alembicの初期化（マイグレーションツール）
   ```
   alembic init alembic
   ```
5. 設定ファイルの編集(alembic.ini)
    ```
    sqlalchemy.url = sqlite:///./database.db
    ```
6. 設定ファイルの編集(env.py)
7. マイグレーションの実行
    ```
    alembic revision --autogenerate -m "create player table"
    alembic upgrade head
    ```
9. 初期データ投入
    ```
    alembic revision -m "insert initial player"
    ```
10. コードの編集(投入データ定義)
11. 実行
    ```
    alembic upgrade head
    ```

## 依存性の注入

1. 注入するメソッドの作成
    ```
    def get_user_service(
        db: Session = Depends(get_db),
    ) -> UserService:
        repo = UserRepository(db)
        return UserService(repo)
   ```
2. router層での実装
    ```
    router = APIRouter(prefix="/user",tags=["user"])

    @router.get("/")
    def get_users(service: UserService = Depends(get_user_service))
        return service.get_user()
    ```
3. service層での実装
    ```
    class UserService
        def __init_(self,repository: UserRepository):
            return self.repository = repository
        
        def get_user(self):
            return self.repository.get_user()
    ```
4. repository層での実装
    ```
    class UserRepository
        def __init_(self,db: Session):
            self.db = db
        
        def get_user(self):
            return self.db.execute(select(User)).scalars().all()
    ```

## pytestの導入

```
pip install pytest
pip install pytest-cov

# APIテスト用
pip install httpx

testsフォルダを作成
ファイル名を[test_]で始まるように定義
関数名を[test_]で始まる関数名で定義

# 実行
pytest tests/ファイルパス

# 実行(printを表示)
pytest -s tests/ファイルパス

# カバレッジ取得しながら実行（C0/C1分岐）
pytest --cov=app --cov-branch --cov-report=xml
pytest --cov=app --cov-branch --cov-report=html
```




