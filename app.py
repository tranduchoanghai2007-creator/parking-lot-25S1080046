PHI_MOI_GIO = 7000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}

bai_xe = []  # mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}


def gui_xe(bien_so, loai, gio_vao):
    if not bien_so or loai not in GIA_CO_BAN:
        return False
    if not isinstance(gio_vao, int) or isinstance(gio_vao, bool) or not (0 <= gio_vao <= 23):
        return False
    if len(bai_xe) >= SUC_CHUA:
        return False
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False

    bai_xe.append({
        "bien_so": bien_so,
        "loai": loai,
        "gio_vao": gio_vao,
    })
    return True


def xem_bai_xe():
    if not bai_xe:
        print("Bãi xe hiện đang trống.")
    else:
        for xe in bai_xe:
            print(f"Biển số: {xe['bien_so']} | Loại xe: {xe['loai']} | Giờ vào: {xe['gio_vao']}")
    return max(0, SUC_CHUA - len(bai_xe))


def lay_xe(bien_so, gio_ra):
    if not bien_so or not isinstance(gio_ra, int) or isinstance(gio_ra, bool) or not (0 <= gio_ra <= 23):
        return -1

    for i, xe in enumerate(bai_xe):
        if xe["bien_so"] == bien_so:
            if gio_ra < xe["gio_vao"]:
                return -1
            so_gio = gio_ra - xe["gio_vao"]
            gio_vuot = max(0, so_gio - 2)
            phi = GIA_CO_BAN[xe["loai"]] + gio_vuot * PHI_MOI_GIO
            bai_xe.pop(i)
            return phi
    return -1


if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
    print("Số chỗ trống ban đầu:", xem_bai_xe())
    print("Gửi xe 1 (hợp lệ):", gui_xe("75A-11111", "xe_may", 7))
    print("Gửi xe trùng biển:", gui_xe("75A-11111", "xe_may", 8))
    print("Gửi loại xe sai:", gui_xe("75A-22222", "xe_dap", 8))
    print("Gửi xe 2 (hợp lệ):", gui_xe("75A-22222", "o_to", 9))
    print("Số chỗ trống hiện tại:", xem_bai
