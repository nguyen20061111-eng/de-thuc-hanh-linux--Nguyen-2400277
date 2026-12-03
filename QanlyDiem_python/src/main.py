import csv
import os


def doc_du_lieu(file_path):
    danh_sach = []

    if not os.path.exists(file_path):
        print("Lỗi: Không tìm thấy file dữ liệu!")
        return []

    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            diem_python = float(row["diem_python"])
            diem_csdl = float(row["diem_cSDL"])

            danh_sach.append({
                "ma_sv": row["ma_sv"],
                "ho_ten": row["ho_ten"],
                "diem_python": diem_python,
                "diem_csdl": diem_csdl
            })

    return danh_sach


def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (diem_python + diem_csdl) / 2


def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Giỏi"
    elif diem_tb >= 6.5:
        return "Khá"
    elif diem_tb >= 5:
        return "Trung bình"
    return "Yếu"


def main():
    file_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "data",
        "sinhvien.csv"
    )

    ds = doc_du_lieu(file_path)

    print("Danh sách sinh viên:")

    for sv in ds:
        diem_tb = tinh_diem_trung_binh(
            sv["diem_python"],
            sv["diem_csdl"]
        )

        print(
            sv["ma_sv"],
            sv["ho_ten"],
            f"{diem_tb:.2f}",
            xep_loai(diem_tb)
        )


if __name__ == "__main__":
    main()
