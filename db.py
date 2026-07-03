from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///clubhub.db")


def run(sql, **params):
    with engine.begin() as conn:
        return conn.execute(text(sql), params)
