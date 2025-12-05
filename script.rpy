# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define i = Character("Ian",color="#599037")
define l = Character("Lina",color= "#aa6c4a")


transform lina_pos:
    anchor (0.5, 1.0)   # supaya posisi dihitung dari kaki
    ypos 1.115          # angka 1.12 cocok untuk tinggi 3508px

image lina blush = At("images/Lina/blush.png", lina_pos)
image lina flat = At("images/Lina/flat.png", lina_pos)
image lina sad = At("images/Lina/sad.png", lina_pos)
image lina serious = At("images/Lina/serious.png", lina_pos)




# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene school a s1 day
    with fade

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.


    # These display lines of dialogue.

    i "(Aku adalah Ian,Ian Pratama seorang pekerja kantoran biasa.)"

    i "(aku salah satu orang yang berhasil mendapatkan 19 juta lapangan pekerjaan.)"

    i "(namun,Hari ini adalah hari terakhirku bekerja.karena,anak cucu dari manager akan bekerja di perusahan tempatku bekerja sekarang.)"

    i "(jadi aku di pecat agar anak cucu manager bisa bekerja.)"

    i "(dan saat ini aku sedang berjalan ke kantor untuk terakhir kali nya.)"

    l "Heii,Iann"
    
    i "(suara itu..)"
    
    i "(adalah suara dari pacarku,Selina hannah dipanggil Lina.)"

    i "(aku pun menoleh kebelakang.)"

    show lina blush with fade

    i "ehhh..ada kamu Lin."

    hide lina blush
    show lina serious

    l "katanya kamu di pecat ya?sama pak manager."

    i "ehh..kamu tau darimana tentang itu?"

    l "aku cuman denger aja sih..emangnya benar?"

    i "uhh..."
    hide lina serious
    show lina flat
    menu:
        "jujur.":
            jump choice1
        "bohong.":
            jump choice2
label choice2:
    i "aku gatau emangnya iya?ga pernah dengar soalnya."

    i "aku ga begitu mengikuti masalah yang ada di kantor"

    l "lho itu berita yang paling rame di kantor!ko bisa ga pernah denger."

    i "oh ya?mungkin aku yang kurang update."

    l "kalo memang benar..kamu bakal nyari kerja dimana?"

    i "(aku pun menyelutuk jujur.karena tidak bisa berbohong)"

label choice1:
    i "iya,aku dipecat."

    l "lho kok gitu?kamu ngelakuin apa?"with hpunch
    
    i "ga ngelakuin apa apa.pak manager pecat aku karena ada seseorang penting keluarga manager yang akan bekerja disana."

    i "karena itu aku dipecat agar ada tempat untuk dia bekerja."

    l "emang yah dasar orang dalam."

    l "kalo kamu dipecat,kamu bakal nyari kerja dimana?"

    i "di hati mu hiahh."
    hide lina flat
    show lina blush

    l "iihh seriussss" with hpunch

    i "bercanda hahaha."
    hide lina blush
    show lina flat

    i "kayaknya engga dulu deh."

    i "aku bakal pulang ke kampungku deh."

    i "sekalian mau cuti istirahat."

    hide lina flat
    show lina serious
    l "HAH,SERIUSS?" with hpunch

    i "lah katanya serius.iya,ini serius."

    i "(seketika suasana canggung.)"

    i "ehhh yaudah kita ke kantor yuk udah telat nih."

    i "(kita pun pergi ke kantor bersama.)"

    scene black
    
    scene office_004
    with fade


    i "(saat ini aku sedang mengerjakan pekerjaan terakhirku di perusahaan ini.)"

    i "(sebentar lagi..)"

    i "(aku akan bereskan meja kerjaku..)"

    i "(aku berpikir...haruskah aku mengajak Lina kencan untuk perpisahan ini?)"
    menu:
        "iya.":
            jump choice3
        "tidak":
            jump choice4
        "tidak tahu":
            jump choice5
    
    label choice5:
    i "(hmmm...)"
    
    label choice4:
    i "(aku pikir lebih baik mengajaknya.)"
   
    label choice3:
    i "(baiklah aku akan mengajaknya.)"

    i "(aku akan pergi ke meja Lina yang tepat berada di belakang meja kerja ku.)"
    with fade

    i "Hey Lina,ada waktu sebentar?"

    show lina flat with fade

    l "oh ya?,ada apa?tunggu sebentar yaa masih ada kerjaan yang harus ku selesaikan."

    i "baik aku akan menunggu."

    i "."

    i ".."

    i "..."

    i "...."

    l "oke sudah selesai,ada apa?"

    menu:
        "aku mau mengajak mu berkencan hari ini setelah pulang kerja.":
            jump choice6
        "aku lupa mau bilang apa.":
            jump choice7
    
    label choice7:
        l "????"

        i "oh iya aku mau mengajakmu kencan hari ini."

        i "kamu mau?"

        l "ohhh itu."

    label choice6:
        hide lina flat
        show lina blush
  
        l "aku mau."

        l "setelah pulang kerja kan?"

        l "boleh"

        l "aku akan menunggumu."

        l "sekaligus aku mau menghabiskan waktu bersamamu untuk terakhir kali."

        i "(ya..aku mengajakmu untuk itu...)"

        i "baiklah sampai jumpa aku harus beres beres meja kerjaku."

        l "ya.."
        
        hide lina blush
        with fade

        i "(aku pun kembali ke mejaku dan membereskannya.)"
        
        scene school a s1 evening

        i "(saat ini aku sedang menunggu Lina.di depan kantor.)"

        i "(oh iya!aku lupa merencanakan mau pergi kemana.)"

        i "(aduh kira kira kemana ya?)"

        menu:
            "aquarium.":
                jump choice8
            "taman hiburan":
                jump choice9
            "cafe?":
                jump choice10
    label choice8:
        i "(aquarium?seperti nya terlalu jauh.)"
    label choice9:
        i "(taman hiburan?hari ini sedang tutup.)"
    label choice10:
        i "(sepertinya cafe saja.)"

        l "heii Iann!"

        i "(ah itu dia!)"

        show lina blush with fade

        i "hei Lina sudah selesai?"

        l "iya sudah.hari ini kita mau kemana?"

        i "hari ini kita ke cafe."

        i "tadinya aku mau mengajakmu ke taman hiburan.cuman,aku baru ingat mereka sedang tutup karena butuh banyak perbaikan di tamannya."

        i "tidak apa?"

        l "tidak apa apa ko.asalkan bersamamu hihihi."

        i "aishh kamu ni yah hahaha."

        i "baiklah kita pergi sekarang?"

        l "ayok"
        hide lina blush
        
        with fade
        scene cafe_exterior_evening_1920

        i "(kita sudah sampai,ayo kita masuk.)"
        
        with fade
        scene cafe_interior_day_1920

        i "duduk dimana kira-kira ya?"

        l "disitu bagaimana?"

        i "boleh disitu saja"

        with fade
        scene cafe_interior2_evening_1920

        show lina blush with fade

        i "baiklah silakan pesan duluan."

        l "oke"

        i "(kami pun memesan makanan dan minuman)"
        hide lina blush
        show lina sad
        
        l "jadi mengapa kamu ingin kembali ke kampung mu?"

        i "yaa kalo di ingat lagi aku sudah sekitar 10 tahun tidak pulang sih."

        l "ehh lama juga ya."

        hide lina sad
        show lina flat

        l "tapi kamu masih suka berkabar ke orang tua mu?"

        i "aku masih menghubungi orang tua ku dan mengirimkan uang"

        i "yaa aku juga merindukan kampung halamanku"

        hide lina flat
        show lina serious

        l "tapi mengapa gak langsung mencari kerja lagi?"

        i "kamu tahu kan?mencari kerja itu susah terutama di negara ini."

        i "aku mau istirahat sebentar dari kerjaan di kota."

        i "untuk mencari uang aku akan cari kerja di kampungku meskipun tidak sebanyak dikota sih"

        i "mungkin aku akan istirahat setahun di kampung baru pergi lagi ke kota."

        l "begitu yah.."

        l "kampungmu dimana memangnya?"

        i "kampungku cukup jauh dari kota ini"

        i "nama kampungku..kampung bakwan."

        hide lina serious
        show lina blush

        l "ehh?kampung bakwan?"

        i "iyah,kampung bakwan"

        i "orang-orang disana suka membuat bakwan."

        i "makannya dinamakan kampung bakwan."

        l "ohh seperti itu menarik yak."

        i "ya.."

        i "saat aku pergi apakah kamu masih di kota ini?"

        i "aku harap kamu masih berada di kota ini."

        hide lina blush
        show lina sad

        l "aku masih akan di kota ini ko aku memang tinggal di kota ini."

        l "tidak usah khawatir jika aku tidak berada di kota ini"

        l "aku akan mengabarkanmu"

        l "akan selalu mengabarkanmu"

        i "ya,baiklah aku juga akan mengabarkan mu juga"
        
        scene black with fade
        i "(makanan dan minuman pun datang kami pun makan sambil ngobrol kecil.)"

        i "(lalu selesai makan kita langsung pulang.)"

        scene city a nightlights with fade

        hide lina sad with fade

        i "saatnya kita pulang"

        l "ya.."

        i "aku akan mengantarmu pulang karena sudah malam."

        l "terimakasih"

        scene park a s1 nightlights with fade
        i "..."
        scene school a s5 night with fade
        i "..."
        scene house a nightlights with fade
        i "..."

        l "kita sudah sampai"

        show lina blush with fade

        l "terimakasih ya,Ian"

        l "untuk selama ini di tempat kerja."

        l "untuk selama ini menjadi pacarku."

        l "tapi kita akan berpisah"

        l "namun aku yakin bahwa kita akan bertemu lagi"

        i "ya aku percaya"
        hide lina blush
        show lina sad

        i "kita.."

        i "pasti akan bertemu lagi."

        i "terimakasih atas semuanya ya,Lina"

        i "pasti kita akan bertemu lagi"

        i "aku pulang dulu."

        i "masih ada yang harus ku urus juga di apartemen"

        l "ya..sampai jumpa"

        i "ya..."
        hide lina sad
        show lina blush

        scene black

        i "(aku pun pulang ke apartemen dan bereskan semua barang.)"

        i "(aku harap semua kejadian selama ini tidak ku lupakan)"

        i "(pagi ini aku akan pergi ke kampung ku.)"

        i "(sampai jumpa Lina..)"

        i "(Selina Hannah)"

        l "sampai jumpa Ian pratama."

        i "(THE END SAD ENDING WAIT EMG ADA ENDING LAIN?)"
        with fade


    # This ends the game.

    return
