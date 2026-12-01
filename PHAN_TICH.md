# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm                     | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ              | Trả về trong các bẫy |
| ----------------------- | ---------------------- | ------------------------------ | -------------------- |
| `choose_count_v1(n, k)` | n, k: int              | số cách chọn k hộp trong n hộp | trả về 0 nếu n < 0, k < 0 hoặc k > n
| `choose_count_v2(n, k)` | n, k: int              | số cách chọn k hộp trong n hộp | trả về 0 nếu n < 0, k < 0 hoặc k > n
| `prize_message(n, k)`   | n, k: int              | thông báo số cách chọn hộp     | trả về thông báo dữ liệu không hợp lệ nếu n <= 0 hoặc k <= 0; thông báo không đủ hộp nếu k > n

## 2. Giải pháp 1

Ý tưởng: dùng đệ quy đê chia bài toán lớn thành bài toán nhỏ hơn, dùng lru_cache để lưu kết quả đã tính, tránh tính lại cùng 1 bài nhiều lân

Minh họa trên ví dụ ở mục 1:
n = 5, k = 2:

C(5, 2) = C(4, 1) + C(4, 2)
        = 4 + 6
        = 10

Nếu k = 0 hoặc k = n thì trả về 1 vì chỉ có một cách chọn

Mã giả:
hàm choose_count_v1(n, k):
    nếu n < 0 hoặc k < 0 hoặc k > n:
        trả về 0

    nếu k = 0 hoặc k = n:
        trả về 1

    trả về choose_count_v1(n-1, k-1) + choose_count_v1(n-1, k)


Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:
điều kiện dừng: k = 0 hoặc k = n
công thức kết hợp: Cộng kết quả của hai bài toán nhỏ
điều kiện tiến triển: Mỗi lần gọi đệ quy, n giảm 1 nên bài toán tiến đến điều kiện dừng

## 3. Giải pháp 2

Ý tưởng: dùng vòng lặp và 1 danh sách result để lưu số cách chọn, mỗi lần xét 1 hộp, chương trình cập nhật số cách chọn dựa trên kết quả đã có, vòng lặp trong chạy ngược để giữ kết quả cũ

Minh họa trên ví dụ ở mục 1:
n = 5, k = 2:

ban đầu:result = [1, 0, 0]

sau mỗi lần xét thêm một hộp
số hộp đang xét | result
ban đầu         |[1, 0, 0]
1               |[1, 1, 0]
2               |[1, 2, 1]
3               |[1, 3, 3]
4               |[1, 4, 6]
5               |[1, 5, 10]

Kết quả cuối cùng là result[2] = 10.

Mã giả:
hàm choose_count_v2(n, k):
    nếu n < 0 hoặc k < 0 hoặc k > n:
        trả về 0

    tạo danh sách result gồm k + 1 phần tử bằng 0
    result[0] = 1

    với i từ 1 đến n:
        với j từ k về 1:
            nếu j <= i:
                result[j] = result[j] + result[j-1]

    trả về result[k]

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:
giải pháp 2 không sử dụng đệ quy nên không có ba câu hỏi kiểm tra đệ quy
chương trình sử dụng hai vòng lặp để tính kết quả và không phát sinh call stack đệ quy

## 4. Đo thời gian và số lời gọi

| Kích thước   | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
| ----------   | ------------------ | ------------------ | -------------- | -------------- |
|n = 16, k = 8 |0.00004027          |0.00001279          | 129            |Không đệ quy|
|n = 18, k = 9 |0.00039280          |0.00009802          |163             |Không đệ quy|
|n = 20, k = 10|0.00048158          |0.00006762          |201             |Không đệ quy|
|n = 22, k = 11|0.00021334          |0.00012170          |243             |Không đệ quy|

Phiên bản Python: 3.14.5
Máy đo: Windows-11-10.0.22631-SP0

## 5. So sánh

| Tiêu chí                             | Giải pháp 1                                          | Giải pháp 2 |
| ------------------------------------ | -----------                                          | ----------- |
| Thời gian (Big-O)                    |O(n × k)                                              |O(n × k)|
| Bộ nhớ phụ, kể cả call stack (Big-O) |O(n × k), có lưu cache và call stack O(n)             |O(k), không có call stack đệ quy|
| Kết quả đo                           |Chậm hơn trong cả 4 lần đo                            |Nhanh hơn trong cả 4 lần đo|
| Dễ đọc, dễ bảo trì                   |Dễ hiểu công thức đệ quy nhưng cần hiểu cache         |Dễ theo dõi vòng lặp và danh sách kết quả|
| Phù hợp với bối cảnh                 |Phù hợp học đệ quy và bài toán con                    |Phù hợp tính toán với n lớn, tiết kiệm bộ nhớ|

Giải pháp được chọn và lý do:
Chọn giải pháp 2 vì có thời gian chạy nhanh hơn trong cả 4 lần đo,
sử dụng bộ nhớ phụ O(k), không sử dụng đệ quy nên tránh được nguy cơ tràn call stack
Ngoài ra, cách viết bằng vòng lặp cũng dễ theo dõi và phù hợp với bài toán cần tính số cách chọn hộp quà

## 6. Chạy tay

| Bước | Giải pháp 1                               | Giải pháp 2 |
| ---- | -----------                               | ----------- |
|  1   |Tính C(5,2)                                |Khởi tạo result = [1, 0, 0]|
|  2   |Tính C(4,1) + C(4,2)                       |Xét i = 1, cập nhật result = [1, 1, 0]|
|  3   |Tính C(4,1) = C(3,0) + C(3,1) = 1 + 3 = 4  |Xét i = 2, cập nhật result = [1, 2, 1]|
|  4   |Tính C(4,2) = C(3,1) + C(3,2) = 3 + 3 = 6  |Xét i = 3, cập nhật result = [1, 3, 3]|
|  5   |C(5,2) = 4 + 6 = 10                        |Xét i = 4, cập nhật result = [1, 4, 6]|
|  6   |Trả về 10                                  |Xét i = 5, cập nhật result = [1, 5, 10]|
|  7   |                                           |Trả về result[2] = 10|

Bài toán con bị tính lặp lại; tổng số lời gọi:
Với giải pháp 1, khi tính C(5,2):
C(3,1) được gọi 2 lần.
C(2,1) được gọi 2 lần.
Nhờ lru_cache, lần gọi sau lấy kết quả đã lưu, không tính lại.
Kết quả:
tổng số lần gọi hàm: 13 lần (bao gồm cả cache hit).
Số trạng thái được tính và lưu cache: 11 trạng thái.
Số lần lấy kết quả từ cache: 2 lần.

Với giải pháp 2, không có đệ quy và không có bài toán con bị tính lặp theo cách gọi hàm đệ quy. Hàm chính được gọi 1 lần.