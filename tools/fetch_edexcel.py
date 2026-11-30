"""Download every public Pearson Edexcel A level Further Mathematics (9FM0) question paper, mark scheme and examiners'
report (Principal Examiner Feedback), plus the specification and the formulae booklet, into official-papers/.

Pearson's course-materials page builds its document list in the browser; the public (non-secure) 9FM0 file names
it lists are copied into FILES below.  June 2026 is still behind the secure login.

Papers (75 marks, 1 h 30 min each): 01 Core Pure 1, 02 Core Pure 2; options 3A Further Pure 1, 3B Further Statistics 1,
3C Further Mechanics 1, 3D Decision 1; 4A Further Pure 2, 4B Further Statistics 2, 4C Further Mechanics 2, 4D Decision 2.
Students sit 01, 02 and two option papers.

Clean names:   EDX-9FM0-{01|02|3A..3D|4A..4D}-{QP|MS|ER}-{JUN19..JUN25|OCT20|OCT21}.pdf
               EDX-9FM0-SPEC.pdf, EDX-9FM0-FORMULAE.pdf

Usage: python tools/fetch_edexcel.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "official-papers")
BASE = "https://qualifications.pearson.com/content/dam/"
UA = {"User-Agent": "Mozilla/5.0"}
D = "pdf/A-Level/Mathematics/2017/Exam-materials/"
S = "pdf/A%20Level/Mathematics/2017/specification-and-sample-assesment/"

OPTS = ["3a", "3b", "3c", "3d", "4a", "4b", "4c", "4d"]
FILES = []
for date_q, date_m, qdates in [
        ("2025", "20250814", {"01": "20250521", "02": "20250523", "3a": "20250619", "3b": "20250614", "3c": "20250607", "3d": "20250621",
                              "4a": "20250624", "4b": "20250624", "4c": "20250624", "4d": "20250624"}),
        ("2024", "20240815", {"01": "20240523", "02": "20240604", "3a": "20240620", "3b": "20240615", "3c": "20240608", "3d": "20240622",
                              "4a": "20240625", "4b": "20240625", "4c": "20240625", "4d": "20240625"}),
        ("2023", "20230817", {"01": "20230526", "02": "20230606", "3a": "20230623", "3b": "20230617", "3c": "20230615", "3d": "20230624",
                              "4a": "20230627", "4b": "20230627", "4c": "20230627", "4d": "20230627"}),
        ("2022", "20220818", {"01": "20220526", "02": "20220609", "3a": "20220616", "3b": "20220618", "3c": "20220623", "3d": "20220624",
                              "4a": "20220628", "4b": "20220628", "4c": "20220628", "4d": "20220628"})]:
    for p, qd in qdates.items():
        FILES += [f"9fm0-{p}-que-{qd}.pdf", f"9fm0-{p}-rms-{date_m}.pdf", f"9fm0-{p}-pef-{date_m}.pdf"]
# October 2021
for p, qd in {"01": "20211005", "02": "20211008", "3A": "20211109", "3B": "20211016", "3C": "20211019", "3D": "20211021",
              "4A": "20211023", "4B": "20211023", "4C": "20211023", "4D": "20211023"}.items():
    q = f"9fm0-4d-que-{qd}.pdf" if p == "4D" else f"9FM0_{p}_que_{qd}.pdf"      # Pearson lists the 4D paper in lower case
    FILES += [q, f"9FM0_{p}_rms_20211216.pdf", f"9FM0_{p}_pef_20211216.pdf"]
# October 2020
for p, qd in {"01": "20201006", "02": "20201009", "3A": "20201016", "3B": "20201017", "3C": "20201021", "3D": "20201022",
              "4A": "20201024", "4B": "20201024", "4C": "20201024", "4D": "20201024"}.items():
    FILES.append(f"9FM0_{p}_que_{qd}.pdf")
FILES += ["9FM0_01_msc_20201217.pdf", "9FM0_02_msc_20201217.pdf", "9FM0_3A_msc_20201217.pdf", "9FM0_3B_msc_20201217.pdf", "9fm0-3c-msc-20201217.pdf",
          "9FM0_3D_msc_20201217.pdf", "9FM0_4A_msc_20201217.pdf", "9FM0_4B_msc_20201217.pdf", "9FM0_4C_msc_20201217.pdf", "9FM0_4D_msc_20201217.pdf",
          "9FM0_01_pef_20201217.pdf", "9FM0_02-pef_20201217.pdf", "9FM0_3A-pef_20201217.pdf", "9FM0_3B-pef_20201217.pdf", "9FM0_3C_pef_20201217.pdf",
          "9FM0_3D_pef_20201217.pdf", "9FM0_4A_pef_20201217.pdf", "9FM0_4B_pef_20201217.pdf", "9FM0_4C_pef_20201217.pdf", "9FM0_4D_pef_20201217.pdf"]
# June 2019
for p, qd in {"01": "20190604", "02": "20190607", "3A": "20190614", "3B": "20190619", "3C": "20190621", "3D": "20190625",
              "4A": "20190626", "4B": "20190626", "4C": "20190626", "4D": "20190626"}.items():
    FILES += [f"9FM0_{p}_que_{qd}.pdf", f"9FM0_{p}_rms_20190815.pdf", f"9FM0_{p}_pef_20190815.pdf"]

EXTRA = {
    "EDX-9FM0-SPEC.pdf": S + "a-level-l3-further-mathematics-specification.pdf",
    "EDX-9FM0-FORMULAE.pdf": S + "pearson-edexcel-a-level-gce-in-mathematics-formulae-book.pdf",
}


def clean_name(f):
    m = re.match(r"9fm0[-_](01|02|3a|3b|3c|3d|4a|4b|4c|4d)[-_](que|rms|msc|pef)[-_](\d{4})(\d\d)", f, re.I)
    paper, kind, year, month = m.group(1).upper(), m.group(2).lower(), m.group(3), m.group(4)
    kind = {"que": "QP", "pef": "ER"}.get(kind, "MS")
    ser = "OCT" if (month in ("10", "11", "12")) else "JUN"
    return f"EDX-9FM0-{paper}-{kind}-{ser}{year[2:]}.pdf"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = [{"name": clean_name(f), "orig": f, "url": BASE + D + f} for f in FILES]
    rows += [{"name": n, "orig": u.rsplit("/", 1)[1], "url": BASE + u} for n, u in EXTRA.items()]
    names = [r["name"] for r in rows]
    assert len(set(names)) == len(names), [n for n in names if names.count(n) > 1]
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["orig"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["orig"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:34s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
