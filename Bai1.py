# Công cụ tư vấn mua PC mới
def quyet_dinh_mua_pc(so_nam_su_dung, vga, ram_gb, ngan_sach):
    # Danh sách tham chiếu hiệu năng VGA (điểm từ 0-10, GTX 1060 là 5)
    vga_benchmark = {
        "GTX 750": 2,
        "GTX 960": 3.5,
        "GTX 1050": 4,
        "GTX 1060": 5,  # Tiêu chuẩn
        "GTX 1070": 6.5,
        "GTX 1080": 7.5,
        "RTX 2060": 8,
        "RTX 3060": 9,
        "RTX 4060": 9.5
    }

    # Chuẩn hóa các giá trị về thang 0-1
    so_nam = min(so_nam_su_dung / 10, 1)
    diem_vga = 1 - (vga_benchmark.get(vga, 5) / 10)
    diem_ram = max(1 - (ram_gb / 16), 0) 
    diem_ngan_sach = min(ngan_sach / 10, 1)

    # Định nghĩa trọng số cho từng yếu tố
    trong_so = {
        "so_nam_su_dung": 0.20,
        "vga": 0.40,
        "ram": 0.20,
        "ngan_sach": 0.20
    }

    # Tính điểm quyết định (tổng hợp các yếu tố)
    diem_quyet_dinh = (
        so_nam * trong_so["so_nam_su_dung"] +
        diem_vga * trong_so["vga"] +
        diem_ram * trong_so["ram"] +
        diem_ngan_sach * trong_so["ngan_sach"]
    ) * 100

    # Đưa ra khuyến nghị dựa trên điểm
    if diem_quyet_dinh >= 50:
        ket_qua = "NÊN MUA PC MỚI"
    else:
        ket_qua = "CHƯA CẦN MUA PC MỚI"

    return diem_quyet_dinh, ket_qua


if __name__ == "__main__":
    print("=== CÔNG CỤ TƯ VẤN MUA PC MỚI ===")
    so_nam = int(input("Máy tính của bạn đã sử dụng bao nhiêu năm? "))
    vga = input("VGA hiện tại của máy (ví dụ: GTX 1060, RTX 3060): ")
    ram_gb = int(input("Dung lượng RAM hiện tại (GB): "))
    ngan_sach = int(input("Ngân sách của bạn (triệu VNĐ): "))

    diem, ket_luan = quyet_dinh_mua_pc(so_nam, vga, ram_gb, ngan_sach)

    print(f"\nĐiểm khuyến nghị: {diem:.2f}/100")
    print(f"Kết luận: {ket_luan}")
