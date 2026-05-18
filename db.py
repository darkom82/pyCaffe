import psycopg2

DB_CONFIG = {
    'host': 'localhost',
    'port': '5432',
    'database': 'caffe_pos',
    'user': 'postgres',
    'password': 'Dared9m.'
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def fetch_operateri():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT operater_id, kratko_ime, lozinka, ime_prezime, aktivan, nivo "
                "FROM operater ORDER BY operater_id"
            )
            return cursor.fetchall()


def save_operater(data):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            if data['operater_id'] <= 0:
                cursor.execute(
                    "INSERT INTO operater (kratko_ime, lozinka, ime_prezime, aktivan, nivo) "
                    "VALUES (%s, %s, %s, %s, %s)",
                    (
                        data['kratko_ime'],
                        data['lozinka'],
                        data['ime_prezime'],
                        data['aktivan'],
                        data['nivo'],
                    ),
                )
                return cursor.rowcount
            cursor.execute(
                "UPDATE operater SET kratko_ime = %s, lozinka = %s, ime_prezime = %s, aktivan = %s, nivo = %s "
                "WHERE operater_id = %s",
                (
                    data['kratko_ime'],
                    data['lozinka'],
                    data['ime_prezime'],
                    data['aktivan'],
                    data['nivo'],
                    data['operater_id'],
                ),
            )
            return cursor.rowcount


def delete_operater(operater_id):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM operater WHERE operater_id = %s", (operater_id,))
            return cursor.rowcount
