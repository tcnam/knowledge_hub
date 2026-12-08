# 📚 Spotify và những câu chuyện chưa kể

<!-- ![Book Cover](../../_meta/assets/<ten-anh-bia>.jpg) -->

## 📋 Properties

| Thuộc tính | Giá trị |
| :--- | :--- |
| **✍️ Tác giả** | `Sven Carlsson` `Jonas Leijonhufvud` |
| **🏷️ Thể loại** | `Business` `Product Mindset` `Tech` |
| **📌 Trạng thái** | `📖 Đang đọc` |
| **🔗 Nguồn / Link** | [Link sách](https://...) |

---

## 🗂️ Tóm tắt & Ghi chú (Toggle List)

<details open>
<summary><b>📖 Khởi nguồn & Nền tảng công nghệ của Spotify</b></summary>

The Spotify Play (được viết bởi hai nhà báo Sven Carlsson và Jonas Leijonhufvud) là một bản tường thuật chi tiết về hành trình của Spotify từ một startup nhỏ tại Stockholm đến khi trở thành bá chủ ngành âm thanh thế giới. Cuốn sách không chỉ nói về âm nhạc, mà là một cuộc chiến công nghệ và chính trị giữa Daniel Ek với những gã khổng lồ như Apple (Steve Jobs), Google và các hãng đĩa quyền lực.

Tại thời điểm đó, những năm giữa thập niên 2000, ngành công nghiệp âm nhạc đang đứng trên bờ vực phá sản:
- Sự sụp đổ của đĩa vật lý: Doanh số bán CD giảm mạnh nhưng người dùng không muốn trả tiền cho nhạc số.
- Nhạc lậu tràn lan: Các nền tảng chia sẻ tệp ngang hàng (P2P) như Napster, LimeWire và Pirate Bay (cũng đến từ Thụy Điển) cho phép người dùng tải nhạc miễn phí chỉ trong vài phút.
- Sự bế tắc của các hãng đĩa: Các ông lớn ngành nhạc lúc đó chỉ biết kiện tụng người dùng, tạo ra một hố sâu ngăn cách giữa nghệ sĩ và công chúng.
- iTunes của Apple đã ra mắt và có thể coi là cứu cánh cho ngành âm nhạc tại thời điểm đó nhưng doanh thu vẫn sụt giảm đáng kể so với trước đó.

Trước khi Spotify ra đời, hai nhà sáng lập đã tích lũy được những nền tảng kiến thức cực kỳ quan trọng từ ngành quảng cáo trực tuyến, tối ưu công cụ tìm kiếm, kiến thức tài chính cũng như mạng lưới quan hệ. Điều sau này ảnh hưởng rất lớn tới ý tưởng hình thành và thành công của Spotify:
- Daniel Ek sinh ngày 21/2/1983 tại Stockholm, Thụy Điển. Anh lớn lên trong gia đình lao động bình thường và bắt đầu lập trình từ rất sớm. Khoảng 13–14 tuổi, Ek đã tự làm website cho doanh nghiệp nhỏ để kiếm tiền. Có thời điểm khi còn là thiếu niên, anh kiếm được nhiều hơn cả cha mẹ mình. Trước Spotify, Daniel Ek từng:
  - Sáng lập công ty quảng cáo trực tuyến Advertigo
  - Làm việc tại Stardoll
  - Tham gia nền tảng thương mại điện tử Tradera (sau này được eBay mua lại)
- Martin Lorentzon sinh ngày 1/4/1969 tại Thụy Điển, lớn hơn Daniel Ek khoảng 14 tuổi. Ông học kinh tế và kỹ thuật tại Chalmers University of Technology. Trước Spotify, Lorentzon đã rất thành công trong lĩnh vực công nghệ. Ông đồng sáng lập TradeDoubler — công ty quảng cáo trực tuyến lớn ở châu Âu. Khi bán cổ phần TradeDoubler, ông trở thành triệu phú và sau đó đầu tư vào ý tưởng của Daniel Ek. Vai trò của Martin Lorentzon tại Spotify:
  - Cung cấp vốn ban đầu
  - Hỗ trợ chiến lược kinh doanh
  - Dùng kinh nghiệm startup để giúp Spotify phát triển quốc tế

Trong những năm đầu, Daniel Ek tập trung sản phẩm và công nghệ, còn Lorentzon lo tài chính, đầu tư và mở rộng doanh nghiệp.

Thay vì nhìn âm nhạc dưới góc độ nghệ thuật thuần túy như các nghệ sĩ, bộ đôi này nhìn nhận cuộc khủng hoảng nhạc lậu dưới lăng kính của những chuyên gia dữ liệu và quảng cáo. Họ nhận thấy Pirate Bay có hàng triệu người dùng nhưng không có cách nào kiếm tiền bền vững. Chính kinh nghiệm trong quá khứ giúp họ nhận ra một "đại dương xanh": Nếu có thể biến những người dùng nhạc lậu này thành một mạng lưới hợp pháp, họ có thể dùng quảng cáo để nuôi sống hệ thống. Ngoài ra còn áp dụng mô hình Premium: Dùng âm nhạc miễn phí làm mồi nhử để thu hút tệp khách hàng khổng lồ, sau đó dùng doanh thu quảng cáo hoặc gói thuê bao trả phí (Premium) để chi trả bản quyền cho các hãng đĩa.

Để hiện thực hóa ý tưởng "phát nhạc tức thì" và đánh bại iTunes của Apple, Spotify đã xây dựng một nền tảng kỹ thuật ưu việt để xóa bỏ độ trễ (latency):
- Cơ chế Hybrid P2P thông minh: vừa áp dụng đồng thời mô hình server-client và Peer-to-Peer
  - Bài hát sẽ được cache trong máy của người dùng, máy của người dùng sẽ đóng vai trò là peer trong mạng peer-to-peer
  - Đối với lần nghe đầu tiên hoặc bài hát random tự chọn thì server sẽ gửi nội dung bài hát
- Smart buffering: Spotify chỉ tải vài giây đầu của bài hát ngay khi bạn click, tạo cảm giác nhạc phát ra "ngay tức thì" (dưới 200ms), trong khi phần còn lại sẽ được tải ngầm sau đó.
- Dùng mối quan hệ danh tiếng sẵn có để mời những tài năng trẻ, chuyên gia hàng đầu từ các trường đại học về làm việc cho mình.

</details>

<details>
<summary><b>📖 Cuộc chiến bản quyền & Tiến vào thị trường Mỹ</b> — <i>17-Jun-2026</i></summary>

Ban đầu, Daniel tưởng việc xin bản quyền âm nhạc là việc dễ nhưng thật sự đây là việc khó nhất để Spotify có thể xuất hiện trên thị trường. Khi nghe tới ý tưởng phân phối âm nhạc miễn phí, các ông lớn trong ngành lúc đó là Universal Music Group, Sony Music Entertainment, Warner Music Group đều từ chối do không tin vào lợi nhuận của ngành quảng cáo. Chỉ đến khi Petra Hansson (trưởng bộ phận pháp lý phụ trách chính trong việc thương thảo với các ông lớn trong ngành âm nhạc) đưa ra đề xuất về mô hình Premium thì các ông lớn mới chịu ngồi vào bàn đàm phán. Sau quá trình hàng năm trời, Spotify cuối cùng cũng lần đầu ra mắt chính thức vào năm 2008 tại một số quốc gia ở châu Âu và ngay lập tức đạt được nhiều cú hích lớn.

Không lâu sau đó, các cổ đông mới tham gia tạo áp lực buộc Spotify phải nhanh chóng đạt được một vài thứ sau:
- Gia hạn giấy phép ở châu Âu
- Tiến hành IPO
- Tiến vào thị trường Mỹ

Khi Daniel Ek mang mô hình kinh doanh của mình sang Mỹ, ông đã vấp phải một "bức tường lửa" từ các hãng đĩa lớn (Universal, Sony, Warner). Những rào cản lớn nhất bao gồm:
- Bóng ma mang tên "Napster" và nỗi sợ vi phạm bản quyền: Đầu thập niên 2000, các dịch vụ chia sẻ nhạc lậu (P2P) như Napster đã tàn phá doanh thu của ngành âm nhạc Mỹ. Các hãng đĩa trở nên cực kỳ đa nghi với bất kỳ công nghệ nào cho phép nghe nhạc "miễn phí" hoặc "trực tuyến". Họ coi Spotify như một mối đe dọa trực tuyến tiếp theo thay vì một giải pháp cứu cánh.
- Mô hình Freemium bị từ chối kịch liệt: Spotify kiên quyết giữ mô hình Freemium (nghe miễn phí có quảng cáo xen kẽ để thu hút người dùng, rồi chuyển đổi họ sang gói Premium trả phí). Tuy nhiên, các hãng đĩa Mỹ đòi hỏi người dùng phải trả tiền ngay từ đầu. Họ lo ngại việc cho nghe miễn phí sẽ "giết chết" doanh số bán đĩa CD và doanh thu tải nhạc kỹ thuật số (vốn đang được thống trị bởi iTunes của Apple — theo các nguồn tin Steve Jobs có tác động tới các hãng thu âm lớn để ngăn cản Spotify).
- Hệ thống pháp lý và bản quyền phức tạp hơn so với châu Âu.

Để các hãng đĩa gật đầu, Spotify đã phải chấp nhận nhượng bộ bằng việc ký các bảo hiểm Schmuck (khi một bên bán tài sản hoặc cấp quyền sử dụng nhưng sợ rằng mình bị hớ vì trong tương lai giá trị của nó sẽ tăng vọt, họ sẽ yêu cầu giữ lại một phần cổ phần hoặc quyền chọn mua cổ phiếu — equity/stock options — của công ty mua) cùng với đó là thỏa thuận chia sẻ lợi nhuận rất có lợi cho các hãng đĩa.

Ngoài ra, Spotify cũng nhận được sự giúp đỡ từ Sean Parker (Cựu Chủ tịch Facebook, Đồng sáng lập Napster). Parker đã đầu tư vào Spotify và gia nhập hội đồng quản trị. Quan trọng hơn, Parker đã dùng tầm ảnh hưởng và mạng lưới mối quan hệ khổng lồ của mình tại Thung lũng Silicon và Hollywood để kết nối, thuyết phục các giám đốc hãng đĩa Mỹ ngồi vào bàn đàm phán với Daniel Ek. Parker còn giới thiệu Daniel với Mark Zuckerberg.

Tại hội nghị F8 năm 2011 (ngay sau khi Spotify ra mắt tại Mỹ), Facebook đã công bố hợp tác với Spotify, từ đó giúp Spotify tiếp cận với tệp người dùng khổng lồ của Facebook tại thời điểm đó.

</details>

<details>
<summary><b>📖 Tăng trưởng nóng, Kỷ nguyên di động & Hành trình IPO</b> — <i>23-Jul-2026</i></summary>

Mặc dù có lợi thế về công nghệ nhưng Spotify lo sợ các ông lớn với nguồn vốn dồi dào lấn sân sang thị trường streaming. Điều này đòi hỏi Spotify phải lớn thật nhanh để không bị nuốt chửng. Daniel — founder — giao nhiệm vụ đạt được con số 100 triệu người dùng cho Alex Norstrom.

Công ty phát triển nhanh dẫn tới nhân sự ngày một nhiều, môi trường bắt đầu có sự xung đột giữa nhân sự cũ và nhân sự mới. Người mới không hòa nhập được với văn hóa đã tồn tại ở Spotify. Cổ đông đa dạng hơn đồng nghĩa với nhiều yêu cầu hơn, Daniel phải kiếm cách làm hài lòng họ.

Spotify từng bí mật phát triển Spotify TV — một phiên bản truyền hình cáp kỹ thuật số nhưng tối ưu nội dung cho người dùng và cho phép phát lại — nhưng thất bại do chi phí bản quyền quá lớn cũng như các sản phẩm trên thị trường đã ra mắt và đã có người dùng.

Khi Apple ra mắt iPhone, kỷ nguyên điện thoại di động bùng nổ, người dùng chuyển sang dùng thiết bị di động — nơi Spotify còn nhiều hạn chế (chỉ dùng được khi đã trả phí, bản dùng thử miễn phí thời gian quá ngắn). Spotify buộc phải thỏa thuận lại bản quyền với các hãng thu âm. Daniel từng thừa nhận nếu việc này không thành công Spotify sẽ sụp đổ trong 6 tháng.

Sau khi đạt được thành công với phiên bản di động, số lượng người dùng miễn phí tăng vọt nhưng điều này khiến công ty chịu khoản lỗ hằng tháng do vẫn phải trả tiền cho các hãng thu âm, mặt khác hệ thống quảng cáo vẫn chưa hoàn thiện.

Nghệ sĩ tự tạo nên nền tảng streaming riêng — Tidal (Fidal), họ rút nhạc trên nền tảng Spotify và upload lên nền tảng này.

Spotify phát hành các tính năng mới, có tính năng thành công, có tính năng thất bại:
- Discovery Weekly: gợi ý ngẫu nhiên các bài hát mỗi tuần dựa trên thị hiếu người dùng, trở thành bệ đỡ cho các nghệ sĩ trẻ.
- Radio: chọn 1 bài hát bất kỳ, sau đó Spotify sẽ chọn ngẫu nhiên 50 bài có giai điệu tương tự.
- Moment: thất bại.

Những nhân tài làm ra các chức năng này không được các lãnh đạo trong Spotify trọng dụng, họ lần lượt rời đi và gia nhập các công ty trí tuệ nhân tạo như DeepMind của Google.

Khi Spotify kỷ niệm 10 năm hoạt động, các dịch vụ truyền phát trực tuyến đã trở thành nguồn doanh thu lớn nhất cho ngành âm nhạc Mỹ. Tăng trưởng đã thực sự quay trở lại với ngành công nghiệp dường như đang chết dần từ năm 1999.

Daniel thay đổi theo sự phát triển của công ty, anh dần xa cách với những người bạn cũ, thay vào đó anh thích các cuộc giao lưu kín tiếng, đầu tư thời gian tạo lập quan hệ với các nhà lãnh đạo tương lai cũng như chủ doanh nghiệp khác. Anh cảm thấy họ có điểm chung là đang phải đối mặt với những thách thức mang tính vĩ mô — cụ thể là muốn tác động đến văn hóa.

Barry McCarthy — giám đốc tài chính — đưa ra nhiều thay đổi nhằm mục đích giúp Spotify IPO trên sàn New York. Ông không ngại va chạm với bất kỳ ai.

Spotify buộc phải mở rộng ở New York do gặp vấn đề địa chính trị ở Thụy Điển.

Spotify muốn mua lại Tidal và SoundCloud nhưng không thành do Tidal đòi giá quá cao, còn SoundCloud thì gặp vấn đề vi phạm bản quyền, không chi trả tiền cho nghệ sĩ và các bên thu âm.

</details>

---

## 💡 Sách đã thay đổi góc nhìn của mình thế nào?

> [!TIP] Điểm chuyển biến tư duy (Mindset Shift)
> - **<Bài học / Góc nhìn cốt lõi 1>**
> - **<Bài học / Góc nhìn cốt lõi 2>**

---

## 📚 Tài liệu & Sách liên quan

- [[Xiaomi-quyet-tien-khong-lui]]
