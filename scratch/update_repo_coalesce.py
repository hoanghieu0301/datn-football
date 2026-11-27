with open('src/main/java/org/example/datn_football/repository/SanCaRepository.java', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('@Query(value = """')
if pos == -1:
    raise Exception("Could not find @Query")

new_query = '''@Query(value = """

            SELECT
               san.ten_san_bong as tenSanBong,
               ca.thoi_gian_bat_dau as thoiGianBatDau,
               ca.thoi_gian_ket_thuc as thoiGianKetThuc,
        	   COALESCE(hd.ngay_tao, hdc.created_at) as ngayDat,
        	   hdc.ngay_den_san as ngayDenSan,
               hdc.trang_thai as trangThaiCheckIn,
               hd.ma_hoa_don as maHoaDon,
               hd.id as idHoaDon,
               hd.tien_coc as tienCoc,
               hdc.tien_coc_hdct as tienCocCa,
               hd.trang_thai as trangThaiHoaDon,
               hdc.deleted_at as cancel,
               hd.tong_tien as tongTien,
               hdc.tong_tien as giaCa,
               SUM(hdc.tien_giam_gia) AS tongGiamGia,
               hdc.id as idHdct
        FROM lichbongda.san_ca sc
        JOIN lichbongda.san_bong san ON san.id = sc.id_san_bong
        JOIN lichbongda.ca ca ON ca.id = sc.id_ca
        JOIN lichbongda.hoa_don_chi_tiet hdc ON sc.id = hdc.id_san_ca
        JOIN lichbongda.hoa_don hd ON hdc.id_hoa_don = hd.id
        WHERE hd.id_khach_hang = :id
        GROUP BY sc.id,
                 idHdct,
                 tenSanBong,
                 thoiGianBatDau,
                 thoiGianKetThuc,
                 ngayDenSan,
                 trangThaiCheckIn,
                 maHoaDon,
                 idHoaDon,
                 tienCoc,
                 tienCocCa,
                 cancel,
                 trangThaiHoaDon,
                 tongTien,
                 giaCa,
        		 hd.ngay_tao,
        		 hdc.created_at
        ORDER BY   ngayDat DESC, idHdct DESC
        
        """, nativeQuery = true)
    List<HistoryCustomerBookFieldResponse> findHistoryCustomerBookFieldResponse(@Param("id") Integer id);
}
'''

new_text = text[:pos] + new_query
with open('src/main/java/org/example/datn_football/repository/SanCaRepository.java', 'w', encoding='utf-8') as f:
    f.write(new_text)

print("Updated SanCaRepository successfully!")
