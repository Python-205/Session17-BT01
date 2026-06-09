def clean_and_format_song(song_title, artist_name, genres_string):
    """
    Hàm xử lý và chuẩn hóa thông tin bài hát (String manipulation).
    Trả về chuỗi bài hát định dạng "[Song Title] - [ARTIST NAME]" và danh sách thể loại.
    """
    song_title_clean = song_title.strip().title()
    artist_name_clean = artist_name.strip().upper()
    
    raw_genres = genres_string.split(',')
    genre_list = []
    for genre in raw_genres:
        cleaned_genre = genre.strip()
        if cleaned_genre:  # Bỏ qua nếu là chuỗi rỗng giữa các dấu phẩy
            genre_list.append(cleaned_genre)
            
    print("\nThông tin bài hát sau khi chuẩn hóa:")
    print(f"Tên bài hát: {song_title_clean}")
    print(f"Nghệ sĩ: {artist_name_clean}")
    print(f"Danh sách thể loại: {genre_list}")
    print(f"Số lượng thể loại: {len(genre_list)}")
    
    formatted_song = f"{song_title_clean} - {artist_name_clean}"
    return formatted_song


def manage_playlist_menu(playlist):
    """
    Hàm xử lý Chức năng 2: Quản lý danh sách phát (Menu con).
    """
    while True:
        print("\n========== QUẢN LÝ DANH SÁCH PHÁT ==========")
        print("1. Chèn bài hát vào vị trí bất kỳ")
        print("2. Xóa bài hát theo tên chính xác")
        print("3. Xóa bài hát cuối cùng")
        print("4. Xem Playlist")
        print("5. Quay lại menu chính")
        print("============================================")
        
        sub_choice = input("Chọn chức năng con (1-5): ").strip()
        if not sub_choice.isdigit():
            print("Lựa chọn phải là số nguyên, vui lòng nhập lại.")
            continue
            
        sub_choice = int(sub_choice)
        
        if sub_choice == 1:
            print("\n--- CHÈN BÀI HÁT VÀO PLAYLIST ---")
            index_input = input("Nhập vị trí index muốn chèn: ").strip()
            if not index_input.lstrip('-').isdigit():
                print("Vị trí index phải là số nguyên!")
                continue
            
            insert_index = int(index_input)
            
            song_title = input("Nhập tên bài hát: ")
            artist_name = input("Nhập tên nghệ sĩ: ")
            if not song_title.strip() or not artist_name.strip():
                print("Tên bài hát và Nghệ sĩ không được để trống.")
                continue
                
            genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")
            formatted_song = clean_and_format_song(song_title, artist_name, genres_string)
            
            if insert_index < 0 or insert_index > len(playlist):
                print("\nVị trí chèn không hợp lệ.")
                print("Bài hát sẽ được thêm vào cuối Playlist.")
                playlist.append(formatted_song)
                print(f"\nĐã thêm bài hát vào cuối Playlist: {formatted_song}")
            else:
                playlist.insert(insert_index, formatted_song)
                print(f"\nĐã chèn bài hát vào vị trí index {insert_index}: {formatted_song}")
                
        elif sub_choice == 2:
            print("\n--- XÓA BÀI HÁT THEO TÊN ---")
            song_to_remove = input("Nhập chính xác tên bài hát cần xóa: ").strip()
            
            if song_to_remove in playlist:
                playlist.remove(song_to_remove)
                print(f"\nĐã xóa bài hát khỏi Playlist: {song_to_remove}")
            else:
                print("\nBài hát không tồn tại trong Playlist.")
                
        elif sub_choice == 3:
            print("\n--- XÓA BÀI HÁT CUỐI CÙNG ---")
            # Bẫy 4: Thao tác khi playlist rỗng
            if len(playlist) == 0:
                print("Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
            else:
                removed_song = playlist.pop()
                print(f"Đã xóa bài hát cuối cùng: {removed_song}")
                
        elif sub_choice == 4:
            print("\n--- PLAYLIST HIỆN TẠI ---")
            if len(playlist) == 0:
                print("[Playlist trống]")
            else:
                for idx, song in enumerate(playlist, start=1):
                    print(f"{idx}. {song}")
            print("-------------------------")
            print(f"Tổng số bài hát hiện có: {len(playlist)}")
            
        elif sub_choice == 5:
            break
        else:
            print("Lựa chọn không hợp lệ (Vui lòng chọn từ 1-5).")


def search_and_replace_song(playlist):
    """
    Hàm xử lý Chức năng 3: Tìm kiếm và thay thế tên bài hát.
    Xử lý trực tiếp tính bất biến của chuỗi trong danh sách.
    """
    print("\n--- TÌM KIẾM VÀ THAY THẾ TÊN BÀI HÁT ---")
    search_keyword = input("Nhập từ khóa cần tìm: ")
    replace_keyword = input("Nhập từ khóa thay thế: ")
    
    replaced_count = 0
    changed_songs_logs = []
    
    for i in range(len(playlist)):
        current_song = playlist[i]
        if search_keyword.lower() in current_song.lower():
          
            idx_start = current_song.lower().find(search_keyword.lower())
            while idx_start != -1:
                part_before = current_song[:idx_start]
                part_after = current_song[idx_start + len(search_keyword):]
                current_song = part_before + replace_keyword + part_after
                idx_start = current_song.lower().find(search_keyword.lower(), idx_start + len(replace_keyword))
            
            if current_song != playlist[i]:
                changed_songs_logs.append(f"{playlist[i]}  ->  {current_song}")
                playlist[i] = current_song
                replaced_count += 1
                
    if replaced_count > 0:
        print("\nCác bài hát đã được thay đổi:")
        for idx, log in enumerate(changed_songs_logs, start=1):
            print(f"{idx}. {log}")
        print(f"\nTổng số lần thay thế thành công: {replaced_count}")
    else:
        print("\nKhông tìm thấy bài hát nào chứa từ khóa này.")


def sort_playlist_options(playlist):
    """
    Hàm xử lý Chức năng 4: Sắp xếp danh sách phát.
    """
    print("\n--- SẮP XẾP DANH SÁCH PHÁT ---")
    print("1. Sắp xếp A-Z")
    print("2. Đảo ngược danh sách")
    sort_choice = input("Chọn kiểu sắp xếp: ").strip()
    
    if sort_choice == "1":
        playlist.sort()
        print("\nĐã sắp xếp Playlist theo thứ tự A-Z.")
        print("\n--- PLAYLIST SAU KHI SẮP XẾP ---")
    elif sort_choice == "2":
        playlist.reverse()
        print("\nĐã đảo ngược thứ tự Playlist.")
        print("\n--- PLAYLIST SAU KHI ĐẢO NGƯỢC ---")
    else:
        print("Lựa chọn kiểu sắp xếp không hợp lệ!")
        return
        
    for idx, song in enumerate(playlist, start=1):
        print(f"{idx}. {song}")


def main():
    """
    Hàm điều khiển chính của chương trình (Main Workflow).
    """
    current_playlist = []
    
    while True:
        print("\n========== HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ==========")
        print("1. Thêm bài hát mới & Phân tích dữ liệu")
        print("2. Quản lý danh sách phát")
        print("3. Tìm kiếm và thay thế tên bài hát")
        print("4. Sắp xếp danh sách phát")
        print("5. Thoát chương trình")
        print("=======================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if not choice.isdigit():
            print("Lựa chọn phải là số nguyên, vui lòng nhập lại.")
            continue
            
        choice = int(choice)
        
        if choice == 1:
            print("\n--- THÊM BÀI HÁT MỚI ---")
            song_title = input("Nhập tên bài hát: ")
            artist_name = input("Nhập tên nghệ sĩ: ")
            
            if not song_title.strip() or not artist_name.strip():
                print("\nTên bài hát và Nghệ sĩ không được để trống.")
                continue
                
            genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")
            
            formatted_song = clean_and_format_song(song_title, artist_name, genres_string)
            current_playlist.append(formatted_song)
            print(f"\nĐã thêm bài hát vào Playlist: {formatted_song}")
            
        elif choice == 2:
            manage_playlist_menu(current_playlist)
            
        elif choice == 3:
            if len(current_playlist) == 0:
                print("\Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
            else:
                search_and_replace_song(current_playlist)
                
        elif choice == 4:
            if len(current_playlist) == 0:
                print("\Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
            else:
                sort_playlist_options(current_playlist)
                
        elif choice == 5:
            print("\nDữ liệu Playlist đã được lưu. Đóng hệ thống Spotify Curation.")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 5.")


if __name__ == "__main__":
    main()