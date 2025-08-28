from app import create_app, db

def test_index_redirects_to_login(tmp_path):
    # use in-memory sqlite for tests
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.test_client() as client:
        rv = client.get("/")
        assert rv.status_code in (302, 301)
        assert "/auth/login" in rv.headers["Location"]
