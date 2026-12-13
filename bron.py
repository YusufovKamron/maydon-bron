def bron_qilish(db, maydon, sana, boshi, oxiri, ism):
    db.execute("BEGIN IMMEDIATE")   # ikki so'rov bir paytda yozolmaydi
    band = db.execute(
        "SELECT boshi, oxiri FROM bron WHERE maydon=? AND sana=? "
        "AND ? < oxiri AND ? > boshi", (maydon, sana, boshi, oxiri)).fetchone()
    if band:
        db.execute("ROLLBACK")
        return False, f"{band[0]}:00-{band[1]}:00 band"
    db.execute("INSERT INTO bron VALUES (?,?,?,?,?)",
               (maydon, sana, boshi, oxiri, ism))
    db.execute("COMMIT")
    return True, "Bron tasdiqlandi"
