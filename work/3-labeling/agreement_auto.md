# Độ khớp (tự sinh bởi work/analysis/agreement.py)

| So sánh | Khớp | % | Kappa |
|---|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 26/30 | 86.7 | 0.84 |
| Model v1 với nhãn chốt · cả 30 | 24/30 | 80.0 | 0.75 |
| Model v1 với nhãn chốt · nửa đầu 1–15 (dùng để sửa) | 13/15 | 86.7 | 0.84 |
| Model v1 với nhãn chốt · nửa sau 16–30 | 11/15 | 73.3 | 0.63 |
| Model v2 với nhãn chốt · nửa sau 16–30 (đo sau khi sửa) | 11/15 | 73.3 | 0.63 |
| Model v2 với nhãn chốt · cả 30 (tham khảo, nửa đầu đã nhìn khi sửa) | 26/30 | 86.7 | 0.84 |

## Bảng nhầm lẫn model v1 (hàng = nhãn chốt, cột = model)

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 1 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 3 | 0 | 6 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 2 | 4 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Từng nhãn (model v1, cả 30): số tin nhãn chốt là X / model gắn đúng

- `coc_loc`: 1/1
- `ngoai_bai`: 3/3
- `bam_nut`: 5/6
- `dap_ngan`: 3/3
- `tu_hoi`: 6/9
- `hoi_sau`: 4/6
- `neu_y_rieng`: 2/2

## Tin lệch

| stt | Mã tin | Người 1 | Người 2 | Chốt | Model v1 | Model v2 |
|---|---|---|---|---|---|---|
| 2 | T00288 | hoi_sau | tu_hoi | tu_hoi | tu_hoi | tu_hoi |
| 5 | T00399 | hoi_sau | tu_hoi | hoi_sau | tu_hoi | hoi_sau |
| 13 | T00852 | coc_loc | bam_nut | bam_nut | tu_hoi | bam_nut |
| 20 | T01301 | coc_loc | hoi_sau | hoi_sau | tu_hoi | tu_hoi |
| 24 | T01544 | tu_hoi | tu_hoi | tu_hoi | bam_nut | bam_nut |
| 25 | T01075 | tu_hoi | tu_hoi | tu_hoi | bam_nut | bam_nut |
| 26 | T01068 | tu_hoi | tu_hoi | tu_hoi | bam_nut | bam_nut |
