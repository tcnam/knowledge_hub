# Nội dung note chương 1: overview

## DBMS architecture

1. Transport layer
- Là interface giữa client/app và DBMS
- Các component chính:
    - Session management
    - Authentication và authorization
    - Protocol Management
    - Load balance

2. Query Processor
- Convert query từ phía client sang execution plan
- Các component chính:
    - Query Parser: kiểm tra syntax, đảm bảo query đúng (table, column phải tồn tại)
    - Query rewriter: viết lại query cho tối ưu hơn
    - Query Optimizer: Genenate ra nhiều execution plans rồi chọn plan thực thi tốt nhất thường dựa trên các yếu tố sau:
        - Cost-Based Optimization (CBO): đánh gía chi phí về I/O, CPU, memory usage
        - Heuristic Optimization: apply một vài rule như predicate pushdown để giảm lượng data phải xử lý từ những bước đầu tiên

3. Execution engine
- Thực sự chạy query được generate từ query processor
- Components chính:
    - Local Execution: chạy task trên một máy duy nhất
    - Remote Execution: chia thành nhiều tasks nhỏ sau đó đưa cho các machine khác làm, rồi chỉ collect kết quả thôi
    - Parallel Execution:
- Một vài features xịn của execution engine:
    - Compilation-Based Execution: transform từ declarative sang procedure
    - Adaptive Execution: đổi execution plan ở run time tùy vào tình hình thực tế
    - Vectorized Execution: vector hóa tức xử lý một lần nhiều records chứ không từng records một
    - Dynamic Code Generation (?)

4. Storage engine
- Quản lý cách dữ liệu được lưu trữ, truy cập, thay đổi
- Components chính:
    - Transaction manager: quản lý trạng thái của transaction
    - Lock manager: khóa resource
    - Access methods: định nghĩa các cách lưu, truy cập dữ liệu, kĩ thuật locate và fetch dữ liệu
    - Buffer Manager: lưu dữ liệu hay được truy cập trong RAM trước để giảm I/O
    - Recovery Manager: ghi log định kì để recover nếu có sự cố

## Storage ở đâu, Ram hay disk, layout lưu data ở file level

| Hướng tiếp cận | Ưu điểm | Nhược điểm |
| :--- | :--- | :--- |
| **Lưu trữ ở RAM** *(In-Memory)* | - Hiệu năng đọc/ghi cực cao, độ trễ thấp và ổn định.<br>- Thiết kế engine gọn hơn: do OS đã cung cấp một lớp abstraction quản lý memory rồi, tức là dev sẽ chỉ khai báo allocate và free memory thôi | - Mất điện là mất dữ liệu. <br>- Chi phí cao hơn |
| **Lưu trữ ở Disk** *(Disk-Based)* | - Đảm bảo **Durability** tự nhiên, an toàn khi mất điện hoặc crash.<br>- Lưu trữ được tập dữ liệu lớn hơn RAM rất nhiều với chi phí tối ưu. | - Tốc độ chậm hơn RAM nhiều bậc; chịu ảnh hưởng mạnh bởi Random I/O (đặc biệt trên HDD).<br>- Kiến trúc phức tạp hơn: phải thiết kế data references, serialization formats, freed memory, and fragmentation |

## Dữ liệu được bố trí như thế nào ở file level
- Column-wise
- Row-wise
- Wide Column Stores: nhóm các column có cùng kiểu dữ liệu lại gần nhau gọi là 

## Nên tổ chức cấu trúc dữ liệu của in-disk DB như thế nào:
- Mục tiêu cần đạt được: 
    - lữu trữ, 
    - truy xuất, 
    - chỉnh sửa
- Các implement phổ biến:
    - Data files: thật sự lưu trữ dữ liệu
        - index-organized tables (IOT): records được sắp xếp
        - heap-organized tables (heap files): dữ liệu không cần phải có order
        - hash-organized tables (hashed files): records được tổ chức dứoi dạng bucket, thường sẽ hash id rồi dưa records vào bucket tương ứng
    - Index files: chứa metadata, giúp refer tới data files cụ thể
        - Quản lý secondary index: nên để nó point thẳng tới record luôn hay chỉ nên point tới primary index thôi
        - Clustered index và nonclustered index

## Buffering, Immutability, and Ordering

## Nếu phải hệ thống hóa chương này thì mình sẽ viết như thế nào
- DBMS architecture
- Bản chất của một DBMS là để hoàn thành được các mục tiêu: lưu trữ, truy xuất, chỉnh sửa dữ liệu hiệu quả với từng use case cụ thể
- Để đạt được goal của một DBMS thì các desgin core cần quyết định:
    - Chọn main storage là gì: disk hay ram
    - Chọn chiến lược implement data files và index files
    - Tổ chức sắp xếp records ở data files như thế nào cho hiệu quả với use case hiện tại
    - Một vài yếu tố phụ khi tổ chức dữ liệu: Buffering, Immutability, and Ordering

## Các khái niệm có thể tìm hiểu thêm do chưa thật sự hiểu
- Vectorized Execution


# Nội dung note chương 2: B tree 

## Từ lịch sử tới hiện tại, quá trình phát triển của B Tree

1. Binary Search Trees
2. Disk based structure: cấu trúc, cách hoạt động của ổ cứng ảnh hưởng tới cách thiết kết thuật toán



# Airflow:
1. Để vận hành một airflow thì cần chạy những service nào
- Scheduler
- 
