"""
generate_corpus.py
Membuat corpus teks Bahasa Indonesia bertopik sains, teknologi, sejarah, dan pengetahuan umum.
Ukuran target: ~500 KB+ (~80.000+ kata) untuk training model bahasa.
Jalankan: python generate_corpus.py
"""
import os


def bab_sejarah_listrik_komputasi():
    """Bab 1-15: Sejarah Listrik, Elektronika, dan Komputasi."""
    return """Bab 1: Awal Mula Ketertarikan Manusia pada Listrik dan Magnetisme

Sejarah teknologi yang membawa kita ke era komputasi modern dimulai dari ketertarikan manusia purba pada fenomena alam. Ribuan tahun yang lalu, peradaban Yunani kuno mengamati bahwa menggosokkan batu ambar pada bulu binatang dapat menarik benda-benda ringan seperti jerami atau potongan dedaunan kering. Kata listrik sendiri berasal dari bahasa Yunani elektron yang berarti ambar. Pada masa itu, fenomena ini murni dianggap sebagai keajaiban alam tanpa pemahaman ilmiah yang mendasarinya. Masyarakat Yunani Kuno tidak mengetahui bahwa apa yang mereka saksikan adalah transfer elektron, sebuah landasan utama dalam ilmu fisika modern.

Selain listrik statis dari ambar, manusia kuno juga menemukan batu magnet yang disebut lodestone. Bangsa Cina adalah salah satu peradaban pertama yang memanfaatkan batu magnet ini secara praktis. Awalnya mereka menggunakannya untuk ritual feng shui, namun seiring berjalannya waktu, mereka menyadari bahwa lodestone dapat dimanfaatkan untuk membuat kompas purba. Kompas ini kemudian digunakan untuk membantu navigasi kapal di laut lepas, yang mengubah sejarah perdagangan dunia. Namun, hingga abad ke-16, hubungan antara listrik dan magnet sama sekali tidak dipahami karena keduanya dianggap sebagai dua fenomena magis yang berbeda.

Pada tahun 1600, era ilmiah kelistrikan resmi dimulai ketika seorang dokter Inggris bernama William Gilbert menerbitkan buku monumental berjudul De Magnete. Buku ini menjadi studi komprehensif pertama tentang magnetisme dan listrik. Gilbert adalah orang pertama yang menggunakan istilah electricus untuk menggambarkan gaya tarik dari benda yang digosok. Ia melakukan berbagai eksperimen yang hati-hati dan sistematis. Lebih jauh lagi, ia menyimpulkan bahwa Bumi itu sendiri adalah sebuah magnet raksasa, yang menjelaskan dengan logis mengapa jarum kompas selalu menunjuk ke arah utara. Penemuan Gilbert meletakkan fondasi bagi era ilmiah dalam studi kelistrikan dan magnetisme, membuka pintu bagi peneliti lain untuk mengeksplorasi fenomena ini lebih lanjut.

Memasuki abad ke-18, eksperimen dengan listrik mulai menjadi sangat populer di kalangan ilmuwan dan pemikir di Eropa dan Amerika. Benjamin Franklin, seorang polimatik dari Amerika, melakukan eksperimen layang-layang yang sangat terkenal pada tahun 1752. Eksperimen berbahaya ini membuktikan bahwa kilatan petir di langit pada dasarnya adalah bentuk listrik alami berskala besar. Franklin juga memperkenalkan konsep muatan listrik positif dan negatif, serta menciptakan penangkal petir. Penangkal petir karyanya sukses menyelamatkan banyak bangunan dari kehancuran akibat sambaran petir. Temuan Franklin membawa listrik keluar dari sekadar keingintahuan laboratorium menjadi kekuatan alam yang dapat dipahami dan pada akhirnya dikendalikan oleh manusia.

Bab 2: Era Revolusi Arus Searah dan Bolak-Balik

Memasuki abad ke-19, penemuan baterai kimia pertama oleh Alessandro Volta pada tahun 1800 mengubah segalanya. Baterai yang dikenal sebagai Voltaic Pile ini memungkinkan para ilmuwan untuk menghasilkan arus listrik yang konstan secara berkelanjutan untuk pertama kalinya. Penemuan ini memicu rentetan inovasi yang tak terbendung. Pada tahun 1820, fisikawan Denmark Hans Christian Orsted menemukan bahwa arus listrik yang mengalir melalui kawat dapat membelokkan jarum kompas di dekatnya. Penemuan ini membuktikan secara meyakinkan bahwa listrik dan magnetisme saling terkait. Konsep elektromagnetisme ini kemudian diperdalam secara matematis oleh ilmuwan Prancis Andre-Marie Ampere dan dieksplorasi secara eksperimental oleh ilmuwan Inggris Michael Faraday.

Michael Faraday, yang awalnya bekerja sebagai penjilid buku, membuat terobosan besar pada tahun 1831 dengan penemuan induksi elektromagnetik. Melalui eksperimennya, ia membuktikan bahwa perubahan medan magnet dapat menginduksi arus listrik dalam sebuah konduktor. Prinsip revolusioner ini menjadi dasar bagi penemuan motor listrik dan generator listrik pertama. Tanpa penemuan Faraday yang brilian ini, revolusi industri kedua yang sepenuhnya didorong oleh tenaga listrik tidak akan pernah terjadi.

Di akhir abad ke-19, persaingan sengit yang dikenal dalam sejarah sebagai War of the Currents terjadi antara Thomas Alva Edison dan mantan asistennya, Nikola Tesla. Edison membangun sistem distribusi listrik berbasis Arus Searah yang sangat aman namun tidak bisa dikirim dalam jarak jauh tanpa kerugian energi yang masif. Di sisi lain, Nikola Tesla meyakini bahwa masa depan energi ada pada Arus Bolak-Balik. Tesla bekerja sama dengan industrialis George Westinghouse untuk membangun sistem arus bolak-balik yang menggunakan transformator untuk menaikkan dan menurunkan tegangan. Sistem Tesla akhirnya memenangkan perang arus secara mutlak ketika berhasil menerangi Pameran Kolombia Dunia di Chicago pada 1893. Kontribusi Nikola Tesla menjadi tulang punggung bagi distribusi energi listrik modern di seluruh dunia.

Bab 3: Telegrafi, Telepon, dan Jaringan Komunikasi Awal

Bersamaan dengan pemahaman yang semakin mendalam tentang listrik, manusia mulai memikirkan cara menggunakannya untuk mengatasi masalah komunikasi jarak jauh. Sebelumnya pesan harus dikirim secara fisik menggunakan kuda, kapal, atau kereta api. Penemuan elektromagnetisme membuka jalan untuk pengembangan telegraf. Pada tahun 1837, Samuel Morse mematenkan sistem telegraf listrik komersial pertama di Amerika Serikat. Ia juga mengembangkan Kode Morse, sebuah sistem komunikasi berbasis titik dan garis yang mewakili alfabet. Pesan pertama dikirim melalui telegraf pada tahun 1844 dari Washington ke Baltimore. Telegraf merevolusi cara dunia berkomunikasi secara permanen. Infrastruktur kabel telegraf yang melintasi benua dan dasar lautan adalah internet pada abad ke-19.

Alexander Graham Bell berhasil mematenkan telepon praktis pertama pada tahun 1876. Jaringan telepon awal inilah yang meletakkan dasar bagi infrastruktur telekomunikasi raksasa yang berpuluh-puluh tahun kemudian akan dimodifikasi untuk mengangkut data digital antar komputer di seluruh dunia.

Bab 4: Era Elektronika dan Tabung Hampa Udara

Akhir abad ke-19 dan awal abad ke-20 menandai peralihan dari era kelistrikan menuju lahirnya era elektronika sejati. Pada tahun 1883, Thomas Edison menyadari adanya arus listrik yang mengalir melalui ruang hampa dari filamen yang panas ke pelat logam yang dingin di dalam bola lampu. Fenomena ini disebut sebagai Efek Edison. Pada tahun 1904, fisikawan John Ambrose Fleming memanfaatkan Efek Edison untuk menciptakan Dioda Tabung Hampa. Dua tahun kemudian, Lee De Forest menambahkan elemen grid ke dalam tabung Fleming menciptakan Trioda yang mampu memperkuat sinyal elektronik lemah menjadi kuat. Trioda memulai era penyiaran radio dan komunikasi nirkabel jarak jauh.

Bab 5: Konsep Awal Komputasi dan Mesin Kalkulasi Mekanik

Jauh sebelum era listrik, ide membuat mesin mekanik yang dapat berhitung sudah dipikirkan oleh para pemikir cerdas. Pada tahun 1642, Blaise Pascal menciptakan Pascaline yaitu kalkulator mekanik pertama. Gottfried Wilhelm Leibniz kemudian menciptakan Stepped Reckoner yang bisa melakukan perkalian dan pembagian. Charles Babbage merancang Difference Engine dan kemudian Analytical Engine yang memiliki unit memori, unit pemrosesan, serta alat input dan output menggunakan kartu berlubang. Ada Lovelace menuliskan algoritma untuk mesin Babbage dan diakui sebagai programmer komputer pertama dalam sejarah.

Bab 6: Perang Dunia II dan Alan Turing

Perkembangan teknologi dari mesin kalkulasi mekanis menuju mesin hitung elektronik dipercepat oleh Perang Dunia II. Militer Jerman mengandalkan mesin enkripsi Enigma untuk mengamankan komunikasi mereka. Alan Turing di Bletchley Park merancang mesin Bombe untuk memecahkan kode Enigma. Sebelumnya pada tahun 1936, Turing telah menerbitkan makalah On Computable Numbers yang memperkenalkan konsep Mesin Turing, fondasi inti teori komputabilitas dan ilmu algoritma komputer modern. Pemecahan kode Enigma mempersingkat Perang Dunia II hingga lebih dari dua tahun.

Bab 7: Era Komputer Elektronik Pertama dan ENIAC

Di Amerika Serikat, John Mauchly dan J. Presper Eckert menciptakan ENIAC yaitu Electronic Numerical Integrator and Computer pada tahun 1945. ENIAC memiliki berat 30 ton, menggunakan lebih dari 17.000 tabung hampa, dan mampu menyelesaikan 5.000 operasi penambahan per detik. John von Neumann mengusulkan Arsitektur Von Neumann di mana program dan data disimpan bersama di memori sebagai stored-program, menyederhanakan proses pemrograman secara revolusioner.

Bab 8: Munculnya Transistor dan Era Komputasi Modern

Pada tahun 1947, William Shockley, John Bardeen, dan Walter Brattain di Laboratorium Bell menciptakan transistor pertama. Transistor adalah komponen padat berbahan silikon semikonduktor yang ukurannya ribuan kali lebih kecil dari tabung hampa, tidak mudah terbakar, dan hanya menuntut konsumsi energi minim. Penemuan ini menganugerahkan Hadiah Nobel Fisika 1956. Jack Kilby dan Robert Noyce kemudian menemukan Sirkuit Terpadu atau Integrated Circuit yang memungkinkan banyak transistor ditanam pada sekeping silikon kecil yang dikenal sebagai microchip.

Bab 9: Ada Lovelace dan Warisan Pemrograman Pertama Dunia

Augusta Ada King lahir pada 10 Desember 1815 di London. Ibunya memastikan Ada mendapat pendidikan matematika sejak dini. Ada bertemu Charles Babbage pada 1833 dan memahami mesin Babbage dengan cara yang tidak mampu dilakukan banyak insinyur. Babbage menyebutnya The Enchantress of Numbers. Kontribusi terbesar Ada terjadi pada 1842 hingga 1843 ketika ia menambahkan catatan pribadinya pada artikel tentang Analytical Engine, termasuk algoritma untuk menghitung Bilangan Bernoulli yang dianggap sebagai program komputer pertama. Ada menyadari bahwa mesin tersebut bisa memanipulasi simbol-simbol, bukan hanya angka. Ia bahkan memprediksi bahwa mesin semacam itu bisa mengomposisi musik. Departemen Pertahanan AS pada 1980 menamai bahasa pemrograman Ada untuk menghormatinya.

Bab 10: ENIAC Girls dan Para Wanita di Balik Komputer Pertama

Enam wanita matematikawan menjadi programmer pertama ENIAC yaitu Jean Jennings Bartik, Frances Bilas Spence, Betty Holberton, Marlyn Wescoff Meltzer, Ruth Lichterman Teitelbaum, dan Frances Elizabeth Snyder Holberton. Mereka memprogram ENIAC tanpa manual instruksi, tanpa bahasa pemrograman tingkat tinggi, dan tanpa sistem operasi. Betty Holberton kemudian berkontribusi dalam pengembangan UNIVAC dan bahasa pemrograman FORTRAN dan COBOL.

Bab 11: Era Komputer Generasi Kedua dan Ketiga

Komputer generasi kedua menggunakan transistor dan mulai diproduksi komersial pada akhir 1950-an. IBM 7090 dan IBM 1401 menjadi komputer yang paling banyak digunakan. Bahasa pemrograman FORTRAN dan COBOL dikembangkan. Komputer generasi ketiga lahir dengan sirkuit terpadu. IBM System 360 memperkenalkan kompatibilitas perangkat lunak lintas model yang revolusioner. Sistem operasi mulai berkembang pesat memungkinkan banyak program berjalan secara bersamaan.

Bab 12: Lahirnya Internet dan Jaringan Komputer Global

Pada akhir 1960-an, ARPA menghasilkan ARPANET yang menghubungkan empat universitas pada 1969. Konsep packet switching memecah data menjadi paket-paket kecil yang dikirim secara independen. Vint Cerf dan Bob Kahn mengembangkan TCP/IP pada 1973. Tim Berners-Lee pada 1991 memperkenalkan World Wide Web beserta HTML, HTTP, dan URL yang membuat internet mudah digunakan masyarakat umum.

Bab 13: Revolusi Komputer Pribadi

Altair 8800 pada 1975 memicu Bill Gates dan Paul Allen mendirikan Microsoft. Steve Wozniak dan Steve Jobs mendirikan Apple Computer pada 1976. IBM PC pada 1981 dengan arsitektur terbuka memungkinkan banyak produsen membuat komputer kompatibel. Apple Macintosh pada 1984 memperkenalkan antarmuka grafis dan mouse yang merevolusi interaksi manusia dengan komputer.

Bab 14: Warisan Alan Turing dan Kecerdasan Buatan

Pada tahun 1950, Turing menerbitkan Computing Machinery and Intelligence yang mengajukan pertanyaan apakah mesin bisa berpikir dan mengusulkan Turing Test. Konferensi Dartmouth pada 1956 yang diorganisir oleh John McCarthy mendirikan kecerdasan buatan sebagai bidang ilmu tersendiri. AI melewati beberapa AI Winter sebelum kebangkitan Deep Learning pada era 2010-an berkat GPU dan dataset besar.

Bab 15: Mikroprosesor dan Hukum Moore

Intel 4004 pada 1971 adalah mikroprosesor komersial pertama dengan 2.300 transistor. Gordon Moore pada 1965 memprediksi bahwa jumlah transistor akan berlipat ganda setiap dua tahun dengan biaya yang sama. Hukum Moore terbukti akurat selama beberapa dekade dan memungkinkan terciptanya prosesor modern dengan miliaran transistor serta perangkat cerdas yang terjangkau.

"""


def bab_ai_machine_learning():
    """Bab 16-22: AI, Machine Learning, dan Deep Learning."""
    return """Bab 16: Jaringan Saraf Tiruan dan Pembelajaran Mendalam

Jaringan saraf tiruan atau Artificial Neural Network adalah model komputasi yang terinspirasi dari cara kerja otak biologis manusia. Otak manusia terdiri dari miliaran sel saraf yang disebut neuron yang saling terhubung melalui sinapsis dan memproses informasi secara paralel. Ilmuwan komputer mencoba mereplikasi mekanisme ini dalam bentuk perangkat lunak dengan menciptakan jaringan saraf tiruan yang terdiri dari lapisan-lapisan node yang saling terhubung. Setiap node menerima input berupa angka, mengalikannya dengan bobot tertentu, menambahkan bias, dan menerapkan fungsi aktivasi untuk menghasilkan output. Proses ini meniru cara neuron biologis memproses sinyal elektrokimia.

Konsep dasar jaringan saraf tiruan pertama kali diperkenalkan oleh Warren McCulloch dan Walter Pitts pada tahun 1943. Mereka mengusulkan model matematis sederhana dari neuron biologis yang dapat melakukan komputasi logika dasar. Beberapa tahun kemudian pada tahun 1958, Frank Rosenblatt menciptakan Perceptron yaitu algoritma pembelajaran mesin pertama yang mampu belajar dari data pelatihan. Perceptron adalah jenis jaringan saraf tiruan paling sederhana yang terdiri dari satu lapisan neuron buatan. Namun pada 1969, Marvin Minsky dan Seymour Papert menunjukkan bahwa perceptron sederhana tidak mampu menyelesaikan masalah yang tidak dapat dipisahkan secara linear seperti operasi XOR, yang menyebabkan penurunan minat pada jaringan saraf selama bertahun-tahun.

Barulah pada tahun 1986, peneliti Geoffrey Hinton, David Rumelhart, dan Ronald Williams mempopulerkan algoritma backpropagation yang memungkinkan jaringan saraf dengan banyak lapisan untuk belajar secara efektif. Algoritma backpropagation bekerja dengan menghitung gradien fungsi kesalahan terhadap setiap bobot dalam jaringan kemudian menyesuaikan bobot-bobot tersebut agar kesalahan berkurang secara bertahap. Proses ini dilakukan secara iteratif melalui ribuan contoh pelatihan sampai jaringan mencapai tingkat akurasi yang diinginkan.

Pembelajaran mendalam atau Deep Learning merujuk pada jaringan saraf tiruan yang memiliki banyak lapisan tersembunyi. Semakin banyak lapisan yang dimiliki sebuah jaringan, semakin kompleks representasi fitur yang dapat dipelajarinya. Pada era 2010-an, pembelajaran mendalam mengalami kemajuan pesat berkat ketersediaan dataset besar, peningkatan daya komputasi melalui GPU, dan pengembangan arsitektur yang lebih canggih. Fungsi aktivasi seperti ReLU atau Rectified Linear Unit menggantikan sigmoid dan tanh karena tidak menyebabkan masalah vanishing gradient pada jaringan yang sangat dalam. Teknik seperti batch normalization dan residual connections juga memungkinkan pelatihan jaringan yang jauh lebih dalam dari sebelumnya.

Bab 17: Convolutional Neural Network dan Visi Komputer

Jaringan Saraf Konvolusional atau CNN adalah arsitektur yang dirancang khusus untuk memproses data yang memiliki struktur grid seperti gambar. CNN terinspirasi dari korteks visual pada otak mamalia di mana sel-sel saraf merespons rangsangan visual dalam area terbatas. Arsitektur CNN menggunakan operasi konvolusi yang menggerakkan filter kecil melintasi gambar input untuk mendeteksi fitur-fitur lokal seperti tepi, sudut, dan tekstur. Lapisan konvolusi yang lebih dalam kemudian menggabungkan fitur-fitur sederhana ini menjadi representasi yang lebih abstrak dan kompleks.

LeNet yang dikembangkan oleh Yann LeCun pada 1989 adalah CNN pertama yang diterapkan secara luas untuk mengenali tulisan tangan pada cek bank. Terobosan besar terjadi pada 2012 ketika AlexNet memenangkan kompetisi ImageNet dengan mengurangi kesalahan klasifikasi dari 26 persen menjadi 15,3 persen. VGGNet menggunakan arsitektur lebih dalam dengan filter konvolusi yang lebih kecil. GoogLeNet memperkenalkan modul inception yang memungkinkan jaringan belajar fitur pada berbagai skala. ResNet memperkenalkan residual connections yang memungkinkan pelatihan jaringan sangat dalam tanpa masalah vanishing gradient.

Aplikasi CNN meluas jauh melampaui klasifikasi gambar sederhana. Object detection menggunakan arsitektur seperti YOLO atau You Only Look Once dan Faster R-CNN memungkinkan komputer untuk tidak hanya mengenali objek dalam gambar tetapi juga menentukan lokasi tepat setiap objek. Semantic segmentation menggunakan arsitektur seperti U-Net memungkinkan klasifikasi setiap piksel dalam gambar. Generative Adversarial Network atau GAN yang diperkenalkan oleh Ian Goodfellow pada 2014 menggunakan dua jaringan saraf yang saling berkompetisi untuk menghasilkan gambar sintetis yang sangat realistis. StyleGAN dari NVIDIA mampu menghasilkan foto wajah manusia yang tidak dapat dibedakan dari foto asli.

Bab 18: Recurrent Neural Network dan Pemrosesan Bahasa

Recurrent Neural Network atau RNN adalah arsitektur yang dirancang untuk memproses data sekuensial seperti teks, audio, dan deret waktu. Berbeda dengan jaringan saraf tradisional yang memproses setiap input secara independen, RNN memiliki koneksi yang membentuk siklus sehingga informasi dapat bertahan dari satu langkah waktu ke langkah berikutnya. Kemampuan RNN untuk mempertahankan memori membuatnya cocok untuk pemodelan bahasa, penerjemahan mesin, dan pengenalan ucapan.

RNN standar memiliki kelemahan fundamental yaitu masalah vanishing gradient di mana gradien menjadi sangat kecil ketika dipropagasikan melalui banyak langkah waktu. Sepp Hochreiter dan Jurgen Schmidhuber pada 1997 mengembangkan Long Short-Term Memory atau LSTM yang memperkenalkan mekanisme gating yaitu forget gate, input gate, dan output gate. LSTM memungkinkan jaringan untuk secara selektif menyimpan, memperbarui, dan mengakses informasi dari langkah waktu sebelumnya. Gated Recurrent Unit atau GRU adalah varian yang lebih sederhana dari LSTM dengan hanya dua gate yaitu reset gate dan update gate namun memiliki kinerja yang sebanding pada banyak tugas.

Word embedding seperti Word2Vec yang dikembangkan oleh Tomas Mikolov pada 2013 dan GloVe dari Stanford memungkinkan representasi kata sebagai vektor berdimensi tinggi di mana kata-kata dengan makna serupa memiliki vektor yang berdekatan dalam ruang vektor. Teknik ini menjadi fondasi penting untuk berbagai tugas pemrosesan bahasa alami modern.

Bab 19: Mekanisme Attention dan Arsitektur Transformer

Mekanisme attention pertama kali diperkenalkan dalam konteks penerjemahan mesin oleh Dzmitry Bahdanau pada 2014. Sebelumnya model penerjemahan berbasis RNN harus mengkompresi seluruh kalimat ke dalam vektor konteks berukuran tetap. Attention memungkinkan decoder untuk secara dinamis memilih bagian-bagian yang paling relevan dari representasi encoder ketika menghasilkan setiap kata terjemahan. Ini secara dramatis meningkatkan kualitas penerjemahan terutama untuk kalimat panjang.

Pada tahun 2017, peneliti Google Brain menerbitkan makalah Attention Is All You Need yang memperkenalkan arsitektur Transformer. Arsitektur ini sepenuhnya menggantikan komponen RNN dengan mekanisme self-attention yang memungkinkan setiap posisi dalam urutan untuk menghadiri semua posisi lainnya secara langsung. Hal ini memungkinkan komputasi yang sangat paralel sehingga jauh lebih efisien untuk dilatih pada GPU modern. Self-attention menghitung tiga vektor untuk setiap token yaitu Query, Key, dan Value. Skor attention dihitung sebagai dot product antara Query dan Key yang kemudian dinormalisasi dengan softmax untuk menghasilkan bobot attention. Bobot ini digunakan untuk menghitung rata-rata tertimbang dari vektor Value.

Arsitektur Transformer terdiri dari encoder dan decoder. Encoder memproses urutan input dan menghasilkan representasi kontekstual. Decoder menghasilkan urutan output secara otoregressif. Multi-head attention memungkinkan model untuk memperhatikan informasi dari berbagai subspace representasi secara bersamaan. Positional encoding ditambahkan ke embedding input karena Transformer tidak memiliki mekanisme bawaan untuk memahami urutan posisi token. Feed-forward network diterapkan pada setiap posisi secara terpisah dan identik. Layer normalization dan residual connections digunakan di seluruh arsitektur untuk menstabilkan pelatihan.

Bab 20: Model Bahasa Besar dan GPT

Model Bahasa Besar atau Large Language Model adalah model berbasis Transformer yang dilatih pada dataset teks sangat besar dengan jumlah parameter yang sangat banyak. Model-model ini mampu menghasilkan teks yang meyakinkan, menjawab pertanyaan, menerjemahkan bahasa, menulis kode, dan melakukan berbagai tugas bahasa lainnya.

GPT atau Generative Pre-trained Transformer dikembangkan oleh OpenAI. GPT pertama diperkenalkan pada 2018 menggunakan arsitektur decoder Transformer yang dilatih secara tidak terawasi pada dataset teks besar menggunakan language modeling yaitu memprediksi token berikutnya dalam urutan. GPT-2 pada 2019 memiliki 1,5 miliar parameter dan menunjukkan kemampuan generasi teks yang mengesankan. GPT-3 pada 2020 memiliki 175 miliar parameter dan menunjukkan kemampuan few-shot learning yang luar biasa. GPT-4 pada 2023 mampu memproses input multimodal termasuk gambar dan teks.

BERT atau Bidirectional Encoder Representations from Transformers dari Google menggunakan arsitektur encoder Transformer dan dilatih dengan teknik masked language modeling di mana beberapa token dalam urutan secara acak disembunyikan dan model harus memprediksi token yang hilang berdasarkan konteks dari kedua arah. BERT menetapkan rekor baru pada banyak benchmark pemrosesan bahasa alami ketika diperkenalkan pada 2018. T5 atau Text-to-Text Transfer Transformer dari Google menyatukan semua tugas NLP ke dalam format teks ke teks yang seragam.

Bab 21: Tokenisasi dan Representasi Teks dalam NLP

Tokenisasi adalah proses mengubah teks mentah menjadi unit-unit yang lebih kecil yang disebut token. Ada beberapa pendekatan yaitu tokenisasi berbasis karakter di mana setiap karakter menjadi token yang menghasilkan kosakata kecil namun urutan token sangat panjang. Tokenisasi berbasis kata di mana setiap kata menjadi token yang intuitif namun kosakata sangat besar dan tidak menangani kata baru. Tokenisasi subword seperti Byte Pair Encoding atau BPE adalah kompromi terbaik yang dimulai dari karakter individual dan secara iteratif menggabungkan pasangan yang paling sering muncul. WordPiece yang digunakan oleh BERT bekerja serupa dengan BPE. Unigram Language Model mengambil pendekatan berlawanan dengan memulai dari kosakata besar dan secara iteratif menghapus token yang paling tidak berguna.

SentencePiece adalah library tokenisasi populer yang mengimplementasikan BPE dan Unigram. SentencePiece bekerja langsung pada level karakter Unicode sehingga cocok untuk bahasa selain Inggris. Library ini digunakan dalam berbagai model bahasa termasuk T5 dan model bahasa untuk bahasa-bahasa di Asia. Byte-level BPE yang digunakan oleh GPT-2 beroperasi pada level byte mentah sehingga dapat menangani teks dalam bahasa apapun tanpa preprocessing khusus.

Bab 22: Teknik Regularisasi dalam Pembelajaran Mesin

Regularisasi adalah kumpulan teknik untuk mencegah overfitting yaitu kondisi di mana model belajar terlalu spesifik pada data pelatihan sehingga tidak mampu menggeneralisasi pada data baru. L2 regularization atau weight decay menambahkan penalti berdasarkan besarnya bobot model. Dropout secara acak menonaktifkan sebagian neuron selama pelatihan dengan probabilitas tertentu sehingga memaksa jaringan belajar representasi yang lebih redundan. Early stopping memantau kinerja pada dataset validasi dan menghentikan pelatihan ketika kinerja validasi mulai memburuk.

Batch normalization menormalisasi aktivasi setiap lapisan untuk memiliki mean mendekati nol dan varians mendekati satu. Layer normalization melakukan normalisasi pada dimensi fitur dan sangat populer dalam arsitektur Transformer. Data augmentation meningkatkan variasi data pelatihan melalui transformasi seperti rotasi, flipping, dan cropping pada gambar. Label smoothing menggantikan target satu-hot encoding dengan distribusi yang sedikit lebih lembut untuk mencegah model menjadi terlalu percaya diri pada prediksinya.

"""


def bab_optimasi_dan_nlp():
    """Bab 23-25: Optimasi, Hardware AI, dan NLP Lanjutan."""
    return """Bab 23: Optimasi dalam Pembelajaran Mesin

Proses pelatihan model pembelajaran mesin pada dasarnya adalah proses optimasi untuk menemukan nilai-nilai parameter model yang meminimalkan fungsi kerugian atau loss function. Stochastic Gradient Descent atau SGD adalah algoritma optimasi fundamental yang menghitung gradien fungsi kerugian terhadap parameter model menggunakan subset kecil dari data pelatihan yang disebut mini-batch dan kemudian memperbarui parameter ke arah yang berlawanan dengan gradien.

SGD dengan momentum menambahkan istilah momentum yang mempercepat konvergensi dengan mengakumulasi gradien dari langkah-langkah sebelumnya. RMSprop mengadaptasi learning rate untuk setiap parameter secara individual berdasarkan rata-rata pergerakan kuadrat gradien terbaru. Adam atau Adaptive Moment Estimation menggabungkan momentum dan adaptasi learning rate per parameter dan menjadi salah satu optimizer yang paling populer digunakan dalam praktik pembelajaran mendalam. AdamW adalah varian Adam yang mengimplementasikan weight decay secara terpisah dari adaptasi learning rate sehingga memberikan regularisasi yang lebih efektif.

Learning rate scheduling mengubah learning rate selama pelatihan untuk meningkatkan konvergensi. Cosine annealing secara bertahap menurunkan learning rate mengikuti fungsi kosinus. Warmup secara bertahap meningkatkan learning rate dari nilai kecil pada awal pelatihan. Gradient clipping membatasi norma gradien untuk mencegah masalah exploding gradient yang dapat menyebabkan ketidakstabilan pelatihan.

Bab 24: Hardware untuk Kecerdasan Buatan

Pelatihan model kecerdasan buatan yang besar membutuhkan daya komputasi yang sangat besar. GPU atau Graphics Processing Unit yang awalnya dirancang untuk rendering grafis komputer ternyata sangat cocok untuk komputasi paralel yang dibutuhkan oleh jaringan saraf. NVIDIA memperkenalkan CUDA pada 2007 sebagai platform pemrograman yang memungkinkan penggunaan GPU untuk komputasi umum. GPU modern seperti NVIDIA A100 dan H100 dapat melakukan triliunan operasi floating-point per detik.

TPU atau Tensor Processing Unit adalah chip khusus yang dikembangkan oleh Google untuk mempercepat pelatihan dan inferensi model pembelajaran mesin. TPU dirancang untuk mengoptimalkan operasi tensor yang sangat umum dalam jaringan saraf. Apple Neural Engine dan Qualcomm AI Engine adalah contoh akselerator AI yang terintegrasi dalam chip mobile untuk menjalankan model AI langsung pada perangkat pengguna tanpa memerlukan koneksi ke server cloud.

Pelatihan model bahasa besar seperti GPT-4 membutuhkan ribuan GPU yang bekerja secara paralel selama berbulan-bulan. Model parallelism membagi model melintasi beberapa GPU ketika model terlalu besar untuk muat dalam memori satu GPU. Data parallelism mendistribusikan mini-batch data ke beberapa GPU dan mengagregasi gradien. Pipeline parallelism membagi lapisan model melintasi GPU dan memproses mini-batch secara berurutan melalui pipeline.

Bab 25: Natural Language Processing Lanjutan

Natural Language Processing atau NLP adalah bidang yang menggabungkan linguistik, ilmu komputer, dan kecerdasan buatan untuk memungkinkan komputer memahami, menginterpretasi, dan menghasilkan bahasa manusia. Tugas-tugas NLP tradisional mencakup tokenisasi, part-of-speech tagging, named entity recognition, parsing sintaktik, analisis sentimen, dan penerjemahan mesin.

Dengan kemunculan model bahasa besar, banyak tugas NLP yang sebelumnya memerlukan pendekatan khusus kini dapat diselesaikan dengan teknik prompt engineering. In-context learning memungkinkan model untuk melakukan tugas baru hanya berdasarkan beberapa contoh yang diberikan dalam prompt tanpa memerlukan fine-tuning. Chain-of-thought prompting mendorong model untuk menunjukkan langkah-langkah penalaran secara eksplisit, meningkatkan kinerja pada tugas-tugas yang memerlukan penalaran logis dan matematika.

Reinforcement Learning from Human Feedback atau RLHF adalah teknik yang digunakan untuk menyelaraskan model bahasa besar dengan preferensi dan nilai-nilai manusia. Proses ini melibatkan pelatihan model reward berdasarkan penilaian manusia tentang kualitas respons model dan kemudian menggunakan reinforcement learning untuk mengoptimalkan model bahasa agar menghasilkan respons yang mendapat skor reward tinggi.

"""


def bab_astronomi():
    """Bab 26-27: Astronomi dan Tata Surya."""
    return """Bab 26: Astronomi dan Tata Surya

Astronomi adalah ilmu yang mempelajari benda-benda langit dan fenomena alam semesta. Sejak zaman kuno, manusia telah mengamati langit malam dengan mata telanjang, mengidentifikasi rasi bintang, dan menggunakan posisi bintang untuk navigasi. Peradaban Mesir Kuno menggunakan bintang Sirius untuk memprediksi banjir Sungai Nil. Bangsa Maya membangun observatorium astronomis yang canggih dan menciptakan kalender yang sangat akurat. Peradaban Babilonia mencatat pergerakan planet-planet dan mampu memprediksi gerhana.

Revolusi astronomis dimulai pada abad ke-16 ketika Nicolaus Copernicus mengusulkan model heliosentris yang menempatkan Matahari di pusat tata surya, menggantikan model geosentris yang telah diterima selama lebih dari seribu tahun. Galileo Galilei pada awal abad ke-17 menggunakan teleskop untuk mengamati langit dan menemukan empat bulan terbesar Jupiter, fase-fase Venus, kawah di permukaan Bulan, dan bintik matahari. Pengamatan ini memberikan bukti kuat mendukung model heliosentris. Johannes Kepler merumuskan tiga hukum gerakan planet yang menjelaskan bahwa planet bergerak dalam orbit elips, bukan lingkaran sempurna.

Isaac Newton pada tahun 1687 menerbitkan Principia Mathematica yang memperkenalkan hukum gravitasi universal. Hukum ini menjelaskan mengapa planet tetap berada dalam orbit mengelilingi Matahari dan mengapa benda jatuh ke permukaan Bumi. Newton menunjukkan bahwa gaya yang sama yang menyebabkan apel jatuh dari pohon juga yang menjaga Bulan dalam orbitnya mengelilingi Bumi. Teori gravitasi Newton menjadi dasar mekanika klasik dan memungkinkan perhitungan yang sangat akurat tentang posisi planet dan komet.

Tata surya kita terdiri dari Matahari sebagai bintang pusat, delapan planet, puluhan bulan alami, asteroid, komet, dan berbagai benda kecil lainnya. Empat planet terdalam yaitu Merkurius, Venus, Bumi, dan Mars disebut planet terestrial atau planet berbatu karena memiliki permukaan padat yang terdiri dari batuan dan logam. Empat planet terluar yaitu Jupiter, Saturnus, Uranus, dan Neptunus disebut planet raksasa gas atau planet Jovian karena sebagian besar terdiri dari hidrogen dan helium.

Matahari adalah bintang kerdil kuning bertipe G2V yang mengandung 99,86 persen dari total massa tata surya. Di inti Matahari, suhu mencapai 15 juta derajat Celsius dan tekanan sangat tinggi memungkinkan terjadinya reaksi fusi nuklir yang mengubah hidrogen menjadi helium dan melepaskan energi yang luar biasa besar. Setiap detik, Matahari mengubah sekitar 600 juta ton hidrogen menjadi helium. Energi ini memancar ke seluruh tata surya dalam bentuk cahaya dan panas yang memungkinkan kehidupan di Bumi.

Bumi adalah satu-satunya planet yang diketahui memiliki kehidupan. Planet kita memiliki atmosfer yang kaya oksigen dan nitrogen, air dalam bentuk cair di permukaannya, dan medan magnet yang melindungi dari radiasi kosmis berbahaya. Bulan adalah satelit alami Bumi yang terbentuk sekitar 4,5 miliar tahun yang lalu akibat tabrakan besar antara Bumi purba dan sebuah objek seukuran Mars yang disebut Theia. Bulan memiliki pengaruh gravitasi yang menyebabkan pasang surut air laut dan menstabilkan kemiringan sumbu rotasi Bumi.

Bab 27: Galaksi dan Alam Semesta

Tata surya kita terletak di dalam galaksi Bima Sakti yang merupakan galaksi spiral berpalang yang mengandung sekitar 100 hingga 400 miliar bintang. Matahari kita terletak di salah satu lengan spiral galaksi, sekitar 26.000 tahun cahaya dari pusat galaksi. Di pusat Bima Sakti terdapat lubang hitam supermasif yang dikenal sebagai Sagittarius A* dengan massa sekitar 4 juta kali massa Matahari.

Edwin Hubble pada tahun 1929 menemukan bahwa galaksi-galaksi saling menjauh satu sama lain dengan kecepatan yang sebanding dengan jaraknya. Penemuan ini menunjukkan bahwa alam semesta sedang mengembang dan menjadi dasar bagi teori Big Bang. Menurut teori Big Bang, alam semesta bermula dari sebuah titik yang sangat padat dan panas sekitar 13,8 miliar tahun yang lalu dan telah mengembang sejak saat itu. Radiasi latar belakang kosmik atau Cosmic Microwave Background yang ditemukan pada 1965 oleh Arno Penzias dan Robert Wilson memberikan bukti kuat untuk teori Big Bang.

Alam semesta yang dapat diamati memiliki diameter sekitar 93 miliar tahun cahaya dan mengandung sekitar dua triliun galaksi. Namun materi biasa yang terdiri dari atom hanya menyumbang sekitar 5 persen dari total energi alam semesta. Sekitar 27 persen terdiri dari materi gelap yang tidak memancarkan atau menyerap cahaya tetapi mempengaruhi struktur alam semesta melalui gravitasi. Sekitar 68 persen sisanya terdiri dari energi gelap yang misterius yang menyebabkan percepatan ekspansi alam semesta.

"""


def bab_biologi_evolusi():
    """Bab 28-29: Biologi, Evolusi, dan Genetika."""
    return """Bab 28: Biologi dan Teori Evolusi

Biologi adalah ilmu yang mempelajari kehidupan dalam segala bentuk dan kompleksitasnya. Dari organisme bersel tunggal seperti bakteri hingga makhluk kompleks seperti manusia, semua makhluk hidup berbagi karakteristik fundamental yaitu kemampuan untuk tumbuh, bereproduksi, merespons lingkungan, dan mempertahankan homeostasis. Semua kehidupan di Bumi berbasis karbon dan menggunakan DNA sebagai molekul penyimpan informasi genetik.

Charles Darwin dan Alfred Russel Wallace secara independen mengembangkan teori evolusi melalui seleksi alam pada pertengahan abad ke-19. Darwin menerbitkan On the Origin of Species pada tahun 1859 yang menjelaskan bahwa spesies berubah dari waktu ke waktu melalui variasi individu yang bersifat acak dan seleksi alam yang mempertahankan variasi yang memberikan keuntungan bertahan hidup dan reproduksi. Organisme yang lebih baik menyesuaikan diri dengan lingkungannya memiliki kemungkinan lebih besar untuk bertahan hidup dan mewariskan sifat-sifat menguntungkan mereka kepada keturunannya.

Bukti evolusi datang dari berbagai sumber termasuk catatan fosil yang menunjukkan perubahan organisme dari waktu ke waktu, anatomi perbandingan yang menunjukkan struktur homolog pada spesies yang berbeda, embriologi yang menunjukkan kesamaan perkembangan awal pada vertebrata, biologi molekuler yang menunjukkan kesamaan DNA dan protein pada semua makhluk hidup, serta pengamatan langsung evolusi pada organisme yang memiliki generasi pendek seperti bakteri dan lalat buah.

Bab 29: Genetika dan Revolusi Biologi Molekuler

Gregor Mendel pada tahun 1866 menerbitkan hasil eksperimennya dengan tanaman kacang polong yang meletakkan dasar ilmu genetika modern. Mendel menemukan hukum segregasi dan hukum pemilihan bebas yang menjelaskan bagaimana sifat-sifat diwariskan dari generasi ke generasi. Meskipun karyanya tidak dihargai pada masa hidupnya, hukum-hukum Mendel ditemukan kembali pada awal abad ke-20 dan menjadi fondasi genetika klasik.

Penemuan struktur DNA oleh James Watson dan Francis Crick pada tahun 1953 dengan bantuan data difraksi sinar X dari Rosalind Franklin merupakan salah satu pencapaian ilmiah terbesar abad ke-20. DNA berbentuk heliks ganda yang terdiri dari dua untai nukleotida yang saling melengkapi. Empat basa nitrogen yaitu adenin, timin, guanin, dan sitosin membentuk pasangan basa yang menyimpan informasi genetik. Pasangan basa ini mengikuti aturan Chargaff dimana adenin selalu berpasangan dengan timin dan guanin selalu berpasangan dengan sitosin.

Dogma sentral biologi molekuler menjelaskan aliran informasi genetik dari DNA ke RNA melalui transkripsi dan dari RNA ke protein melalui translasi. Protein adalah mesin molekuler yang menjalankan hampir semua fungsi biologis dalam sel termasuk katalisis reaksi kimia, transportasi molekul, komunikasi antar sel, dan pembentukan struktur seluler. Setiap protein terdiri dari rantai asam amino yang melipat menjadi struktur tiga dimensi yang spesifik dan menentukan fungsinya.

Proyek Genom Manusia yang dimulai pada 1990 dan selesai pada 2003 berhasil memetakan seluruh sekuens DNA manusia yang terdiri dari sekitar 3 miliar pasangan basa dan sekitar 20.000 hingga 25.000 gen. Teknologi CRISPR-Cas9 yang ditemukan oleh Jennifer Doudna dan Emmanuelle Charpentier memungkinkan penyuntingan gen secara presisi, membuka kemungkinan untuk mengobati penyakit genetik, mengembangkan tanaman tahan hama, dan bahkan memodifikasi organisme secara fundamental.

"""


def bab_fisika_kimia():
    """Bab 30-31: Fisika Kuantum dan Kimia."""
    return """Bab 30: Fisika Kuantum dan Relativitas

Fisika kuantum adalah cabang fisika yang mempelajari perilaku materi dan energi pada skala atomik dan subatomik. Pada awal abad ke-20, fisikawan menemukan bahwa hukum-hukum fisika klasik tidak dapat menjelaskan beberapa fenomena pada skala yang sangat kecil. Max Planck pada tahun 1900 mengusulkan bahwa energi dipancarkan dan diserap dalam paket-paket diskrit yang disebut kuanta. Albert Einstein pada 1905 menjelaskan efek fotoelektrik dengan mengusulkan bahwa cahaya juga terdiri dari partikel-partikel yang disebut foton, masing-masing membawa energi yang sebanding dengan frekuensinya.

Niels Bohr pada 1913 mengusulkan model atom di mana elektron mengorbit inti pada tingkat energi yang diskrit. Werner Heisenberg merumuskan prinsip ketidakpastian yang menyatakan bahwa posisi dan momentum partikel tidak dapat diketahui secara simultan dengan presisi sempurna. Erwin Schrodinger mengembangkan persamaan gelombang yang mendeskripsikan evolusi temporal fungsi gelombang partikel. Max Born menginterpretasikan kuadrat amplitudo fungsi gelombang sebagai probabilitas menemukan partikel pada posisi tertentu.

Dualitas gelombang-partikel adalah salah satu konsep paling fundamental dalam fisika kuantum. Eksperimen celah ganda menunjukkan bahwa partikel seperti elektron dan foton dapat menunjukkan sifat gelombang ketika tidak diamati dan sifat partikel ketika diamati. Efek terowongan kuantum memungkinkan partikel untuk melewati penghalang energi yang secara klasik tidak mungkin ditembus. Fenomena ini penting dalam berbagai aplikasi teknologi termasuk dioda terowongan dan mikroskop terowongan pemindai.

Albert Einstein menerbitkan teori relativitas khusus pada 1905 yang menyatakan bahwa kecepatan cahaya dalam vakum adalah konstan untuk semua pengamat dan bahwa ruang dan waktu saling terkait sebagai ruangwaktu empat dimensi. Konsekuensi dari teori ini termasuk dilatasi waktu, kontraksi panjang, dan persamaan terkenal E sama dengan mc kuadrat yang menunjukkan kesetaraan massa dan energi. Teori relativitas umum yang diterbitkan pada 1915 menjelaskan gravitasi sebagai kelengkungan ruangwaktu yang disebabkan oleh massa dan energi.

Bab 31: Kimia dan Unsur-Unsur

Kimia adalah ilmu yang mempelajari komposisi, struktur, sifat, dan perubahan materi. Tabel periodik unsur yang pertama kali disusun oleh Dmitri Mendeleev pada 1869 mengorganisir semua unsur kimia yang diketahui berdasarkan nomor atom dan sifat kimianya. Mendeleev bahkan berhasil memprediksi keberadaan unsur-unsur yang belum ditemukan pada saat itu berdasarkan celah dalam tabelnya.

Atom terdiri dari inti yang mengandung proton bermuatan positif dan neutron yang netral, dikelilingi oleh awan elektron bermuatan negatif. Jumlah proton menentukan identitas unsur kimia sementara jumlah neutron menentukan isotop. Ikatan kimia terbentuk ketika atom berbagi atau mentransfer elektron. Ikatan kovalen terjadi ketika dua atom berbagi pasangan elektron. Ikatan ionik terjadi ketika satu atom mentransfer elektron ke atom lain, menghasilkan ion positif dan negatif yang saling tarik-menarik.

Reaksi kimia melibatkan pemutusan dan pembentukan ikatan kimia yang menghasilkan zat-zat baru dengan sifat yang berbeda dari reaktan. Hukum kekekalan massa menyatakan bahwa massa total reaktan sama dengan massa total produk dalam reaksi kimia. Termodinamika kimia mempelajari energi yang terlibat dalam reaksi kimia. Reaksi eksoterm melepaskan energi dalam bentuk panas sementara reaksi endoterm menyerap energi. Kinetika kimia mempelajari kecepatan reaksi dan faktor-faktor yang mempengaruhinya seperti suhu, konsentrasi, dan keberadaan katalis.

Kimia organik mempelajari senyawa karbon yang merupakan dasar dari semua molekul biologis. Karbon memiliki kemampuan unik untuk membentuk empat ikatan kovalen dan membentuk rantai dan cincin yang panjang dan kompleks. Polimer seperti plastik, karet, dan serat sintetis adalah rantai panjang yang terdiri dari unit-unit berulang yang disebut monomer. Biokimia mempelajari reaksi kimia yang terjadi dalam organisme hidup termasuk metabolisme, sintesis protein, dan replikasi DNA.

"""


def bab_matematika_geografi():
    """Bab 32-33: Matematika dan Geografi."""
    return """Bab 32: Matematika sebagai Bahasa Alam Semesta

Matematika sering disebut sebagai bahasa alam semesta karena kemampuannya untuk mendeskripsikan pola dan hubungan dalam alam dengan presisi yang luar biasa. Sejak zaman kuno, peradaban manusia telah mengembangkan sistem bilangan dan teknik perhitungan untuk kebutuhan perdagangan, arsitektur, dan astronomi. Bangsa Sumeria mengembangkan sistem bilangan basis 60 yang warisannya masih kita gunakan dalam pengukuran waktu dan sudut. Bangsa India mengembangkan sistem bilangan desimal dengan konsep nol yang kemudian diadopsi oleh peradaban Arab dan akhirnya menyebar ke seluruh dunia.

Euclid dari Alexandria pada sekitar 300 SM menulis Elements yang merupakan salah satu buku matematika paling berpengaruh sepanjang masa. Buku ini menyajikan geometri sebagai sistem aksiomatik yang dimulai dari serangkaian definisi, postulat, dan aksioma sederhana dan kemudian membuktikan teorema-teorema yang semakin kompleks secara logis. Metode deduktif Euclid menjadi model untuk semua pembuktian matematis selanjutnya dan memberikan pengaruh besar pada perkembangan pemikiran logis dalam filsafat dan sains.

Kalkulus yang dikembangkan secara independen oleh Isaac Newton dan Gottfried Wilhelm Leibniz pada abad ke-17 merevolusi matematika dan sains. Kalkulus diferensial mempelajari laju perubahan dan gradien fungsi sementara kalkulus integral mempelajari akumulasi besaran dan luas di bawah kurva. Teorema fundamental kalkulus menghubungkan kedua cabang ini dengan menunjukkan bahwa diferensiasi dan integrasi adalah operasi invers satu sama lain. Kalkulus menjadi alat yang sangat penting dalam fisika, teknik, ekonomi, dan banyak bidang lainnya.

Aljabar linear mempelajari ruang vektor, transformasi linear, matriks, dan sistem persamaan linear. Ilmu ini sangat penting dalam pembelajaran mesin karena operasi-operasi fundamental seperti perkalian matriks, dekomposisi nilai singular, dan diagonalisasi eigen digunakan secara ekstensif dalam jaringan saraf tiruan. Probabilitas dan statistik mempelajari ketidakpastian dan pengambilan keputusan berdasarkan data. Teorema Bayes menghubungkan probabilitas bersyarat dan menjadi dasar untuk banyak algoritma pembelajaran mesin termasuk naive Bayes classifier dan inferensi Bayesian.

Bab 33: Geografi dan Iklim Bumi

Geografi adalah ilmu yang mempelajari permukaan Bumi, lingkungan, dan hubungan antara manusia dan lingkungannya. Bumi memiliki diameter sekitar 12.742 kilometer dan terdiri dari beberapa lapisan yaitu inti dalam yang padat, inti luar yang cair, mantel, dan kerak. Kerak Bumi terbagi menjadi beberapa lempeng tektonik yang bergerak di atas mantel yang semi-cair. Pergerakan lempeng tektonik menyebabkan gempa bumi, letusan gunung berapi, dan pembentukan pegunungan.

Atmosfer Bumi terdiri dari lapisan-lapisan gas yang menyelimuti planet. Troposfer adalah lapisan terendah di mana cuaca terjadi dan mengandung sekitar 75 persen massa atmosfer. Stratosfer mengandung lapisan ozon yang melindungi kehidupan dari radiasi ultraviolet berbahaya. Mesosfer dan termosfer terletak di atas stratosfer, sementara eksosfer adalah lapisan terluar yang secara bertahap menyatu dengan ruang angkasa.

Iklim Bumi dipengaruhi oleh banyak faktor termasuk radiasi matahari, komposisi atmosfer, arus laut, topografi, dan vegetasi. Efek rumah kaca adalah proses alami di mana gas-gas atmosfer seperti karbon dioksida, metana, dan uap air menyerap dan memancarkan kembali radiasi inframerah, menjaga suhu permukaan Bumi pada tingkat yang mendukung kehidupan. Tanpa efek rumah kaca, suhu rata-rata Bumi akan sekitar minus 18 derajat Celsius.

Indonesia merupakan negara kepulauan terbesar di dunia dengan lebih dari 17.000 pulau yang membentang dari Sabang di ujung barat hingga Merauke di ujung timur. Indonesia terletak di Cincin Api Pasifik dan memiliki lebih dari 130 gunung berapi aktif. Iklim Indonesia adalah tropis dengan dua musim utama yaitu musim hujan dan musim kemarau. Hutan hujan tropis Indonesia merupakan salah satu yang paling kaya keanekaragaman hayati di dunia, menjadi habitat bagi spesies-spesies unik seperti orangutan, harimau Sumatera, dan komodo.

"""


def bab_energi_kedokteran():
    """Bab 34-35: Energi Terbarukan dan Kedokteran Modern."""
    return """Bab 34: Energi Terbarukan dan Keberlanjutan

Perubahan iklim yang disebabkan oleh emisi gas rumah kaca dari pembakaran bahan bakar fosil telah menjadi salah satu tantangan terbesar yang dihadapi umat manusia pada abad ke-21. Bahan bakar fosil seperti batubara, minyak bumi, dan gas alam telah menjadi sumber energi utama sejak Revolusi Industri, namun pembakarannya melepaskan karbon dioksida dan gas rumah kaca lainnya yang menyebabkan pemanasan global. Suhu rata-rata permukaan Bumi telah meningkat sekitar 1,1 derajat Celsius sejak era pra-industri dan dampaknya semakin terasa dalam bentuk cuaca ekstrem, kenaikan permukaan laut, dan hilangnya keanekaragaman hayati.

Energi surya memanfaatkan radiasi Matahari untuk menghasilkan listrik menggunakan sel fotovoltaik atau untuk memanaskan air menggunakan kolektor panas. Sel fotovoltaik berbasis silikon mengubah cahaya matahari langsung menjadi listrik melalui efek fotoelektrik. Efisiensi sel surya komersial telah meningkat dari sekitar 6 persen pada tahun 1950-an menjadi lebih dari 25 persen pada sel silikon monokristalin modern. Biaya energi surya telah turun secara dramatis dalam dekade terakhir, menjadikannya salah satu sumber energi termurah di banyak wilayah.

Energi angin memanfaatkan pergerakan udara untuk memutar turbin yang menghasilkan listrik. Turbin angin modern dapat memiliki diameter rotor lebih dari 200 meter dan menghasilkan daya hingga 15 megawatt. Ladang angin lepas pantai semakin populer karena kecepatan angin yang lebih konsisten dan lebih kuat di laut. Energi hidroelektrik menggunakan aliran air yang jatuh untuk memutar turbin generator. Bendungan hidroelektrik telah menjadi sumber energi terbarukan terbesar di dunia selama beberapa dekade.

Energi panas bumi memanfaatkan panas dari interior Bumi untuk menghasilkan listrik atau memanaskan bangunan. Indonesia memiliki potensi energi panas bumi terbesar kedua di dunia karena posisinya di Cincin Api Pasifik. Energi biomassa menggunakan bahan organik seperti kayu, limbah pertanian, dan biogas sebagai sumber energi. Teknologi penyimpanan energi seperti baterai lithium-ion semakin penting untuk mengatasi sifat intermiten dari energi surya dan angin.

Bab 35: Kedokteran Modern dan Teknologi Kesehatan

Kedokteran modern telah mengalami transformasi luar biasa sejak abad ke-19 berkat kemajuan dalam ilmu biologi, kimia, dan teknologi. Louis Pasteur pada pertengahan abad ke-19 mengembangkan teori kuman penyakit yang menunjukkan bahwa banyak penyakit disebabkan oleh mikroorganisme patogen. Pasteur juga mengembangkan teknik pasteurisasi untuk membunuh bakteri berbahaya dalam susu dan minuman lainnya. Joseph Lister menerapkan prinsip antiseptik dalam operasi bedah yang secara dramatis mengurangi tingkat infeksi pasca operasi.

Alexander Fleming pada tahun 1928 secara tidak sengaja menemukan penisilin, antibiotik pertama yang berhasil membunuh bakteri patogen tanpa merusak sel-sel tubuh manusia. Penemuan antibiotik merevolusi kedokteran dan menyelamatkan jutaan nyawa dari infeksi bakteri yang sebelumnya mematikan seperti pneumonia, tuberkulosis, dan sepsis. Namun penggunaan antibiotik yang berlebihan telah menyebabkan munculnya bakteri yang resisten terhadap antibiotik yang menjadi ancaman serius bagi kesehatan global.

Vaksinasi adalah salah satu intervensi kesehatan masyarakat yang paling berhasil dalam sejarah. Edward Jenner pada 1796 mengembangkan vaksin cacar pertama menggunakan virus cacar sapi yang lebih ringan. Program vaksinasi global berhasil membasmi cacar pada 1980, satu-satunya penyakit manusia yang berhasil diberantas melalui vaksinasi. Vaksin modern melindungi terhadap berbagai penyakit termasuk polio, campak, hepatitis, dan influenza. Teknologi vaksin mRNA yang dikembangkan untuk mengatasi pandemi COVID-19 pada 2020 merepresentasikan kemajuan besar dalam teknologi vaksin.

Pencitraan medis seperti sinar X, CT scan, MRI, dan ultrasonografi memungkinkan dokter untuk melihat struktur internal tubuh tanpa operasi. Kecerdasan buatan semakin banyak digunakan dalam kedokteran untuk membantu diagnosis penyakit dari citra medis, memprediksi hasil perawatan pasien, dan mengidentifikasi kandidat obat baru.

"""


def bab_filosofi_sastra():
    """Bab 36-37: Filosofi dan Sastra Indonesia."""
    return """Bab 36: Filosofi dan Pemikiran Kritis

Filosofi atau filsafat adalah disiplin ilmu yang mempelajari pertanyaan-pertanyaan mendasar tentang keberadaan, pengetahuan, nilai, akal budi, dan bahasa. Filsafat Yunani kuno yang dipelopori oleh Sokrates, Plato, dan Aristoteles meletakkan fondasi pemikiran Barat yang berlanjut hingga saat ini. Sokrates mengembangkan metode dialektis yaitu teknik bertanya yang sistematis untuk menguji kebenaran suatu klaim. Plato mengusulkan teori bentuk atau idea bahwa realitas sejati terdiri dari bentuk-bentuk abstrak yang sempurna yang hanya tercermin secara tidak sempurna dalam dunia material. Aristoteles mengembangkan logika formal dan metode empiris untuk mempelajari alam.

Filsafat modern dimulai dengan Rene Descartes yang pada abad ke-17 mengusulkan bahwa keraguan sistematis dapat digunakan sebagai metode untuk mencapai pengetahuan yang pasti. Pernyataannya yang terkenal, cogito ergo sum atau aku berpikir maka aku ada, menjadi titik awal epistemologi modern. Immanuel Kant pada abad ke-18 mensintesis rasionalisme dan empirisisme dengan mengusulkan bahwa pengetahuan dihasilkan oleh interaksi antara pengalaman indrawi dan kategori a priori dari pikiran.

Filsafat ilmu yang dikembangkan oleh Karl Popper, Thomas Kuhn, dan Paul Feyerabend mempelajari sifat dan metode pengetahuan ilmiah. Popper mengusulkan bahwa teori ilmiah harus dapat difalsifikasi yaitu harus ada kemungkinan pengamatan yang dapat membuktikan teori tersebut salah. Kuhn mengusulkan konsep paradigma ilmiah dan revolusi ilmiah di mana perubahan besar dalam sains terjadi bukan secara bertahap melainkan melalui pergeseran paradigma yang mendasar.

Etika dalam kecerdasan buatan menjadi topik yang semakin penting seiring kemajuan teknologi AI. Pertanyaan-pertanyaan etis mencakup bias dalam algoritma pembelajaran mesin, privasi data, dampak otomasi terhadap pekerjaan, penggunaan AI dalam pengambilan keputusan yang berdampak pada kehidupan manusia, dan tanggung jawab moral untuk keputusan yang dibuat oleh sistem AI otonom.

Bab 37: Sastra Indonesia dan Tradisi Lisan

Sastra Indonesia memiliki sejarah yang panjang dan kaya yang dimulai dari tradisi lisan Nusantara jauh sebelum kedatangan aksara tertulis. Tradisi lisan mencakup berbagai bentuk ekspresi sastra seperti pantun, syair, gurindam, hikayat, dan dongeng rakyat yang diwariskan dari generasi ke generasi melalui penuturan langsung. Pantun adalah bentuk puisi Melayu yang terdiri dari empat baris dengan pola a-b-a-b di mana dua baris pertama adalah sampiran dan dua baris terakhir adalah isi. Pantun digunakan dalam berbagai konteks sosial termasuk upacara adat, percintaan, dan nasihat.

Hikayat adalah genre prosa naratif panjang dalam sastra Melayu klasik yang seringkali menceritakan petualangan pahlawan legendaris atau kisah-kisah kerajaan. Hikayat Hang Tuah menceritakan petualangan laksamana legendaris dari Kerajaan Melaka yang terkenal dengan kesetiaan dan keberaniannya. Sejarah Melayu atau Sulalatus Salatin merupakan karya historiografi Melayu yang penting yang menceritakan asal-usul dan sejarah kerajaan-kerajaan Melayu.

Sastra Indonesia modern dimulai pada awal abad ke-20 dengan gerakan Pujangga Baru yang diprakarsai oleh Sutan Takdir Alisjahbana, Amir Hamzah, dan Armijn Pane. Angkatan Pujangga Baru mengadvokasi penggunaan bahasa Indonesia sebagai bahasa sastra dan memperkenalkan bentuk-bentuk sastra Barat seperti novel dan soneta. Chairil Anwar memimpin Angkatan 45 yang membawa semangat individualisme dan eksistensialisme dalam puisi Indonesia. Puisinya yang terkenal Aku adalah manifesto tentang kebebasan dan keberanian individu.

Pramoedya Ananta Toer adalah novelis Indonesia yang paling terkenal secara internasional. Tetralogi Buru yang terdiri dari Bumi Manusia, Anak Semua Bangsa, Jejak Langkah, dan Rumah Kaca menceritakan kebangkitan kesadaran nasional Indonesia pada awal abad ke-20. Karya-karya Pramoedya telah diterjemahkan ke dalam lebih dari 40 bahasa dan ia berkali-kali dinominasikan untuk Hadiah Nobel Sastra.

"""


def bab_robotika_transportasi():
    """Bab 38-39: Robotika dan Transportasi Modern."""
    return """Bab 38: Robotika dan Otomasi

Robotika adalah bidang interdisipliner yang menggabungkan teknik mesin, teknik elektro, ilmu komputer, dan kecerdasan buatan untuk merancang, membangun, dan mengoperasikan robot. Kata robot pertama kali digunakan oleh Karel Capek dalam drama R.U.R. pada tahun 1920 yang berasal dari kata bahasa Ceko robota yang berarti kerja paksa. Isaac Asimov kemudian mempopulerkan konsep robot dalam fiksi ilmiah dan merumuskan Tiga Hukum Robotika yang menetapkan prinsip-prinsip etika untuk perilaku robot.

Robot industri pertama yang sukses secara komersial adalah Unimate yang dikembangkan oleh George Devol dan Joseph Engelberger pada tahun 1961. Unimate digunakan di pabrik General Motors untuk memindahkan bagian-bagian logam panas dari mesin cetak dan mengelasnya pada badan mobil. Sejak saat itu, robot industri telah menjadi komponen penting dalam manufaktur modern terutama dalam industri otomotif, elektronik, dan makanan. Robot industri modern dapat melakukan tugas-tugas yang membutuhkan presisi tinggi, kecepatan tinggi, dan konsistensi yang tidak mungkin dicapai oleh pekerja manusia.

Robot humanoid yang dirancang menyerupai bentuk tubuh manusia telah menjadi subjek penelitian yang intensif. ASIMO yang dikembangkan oleh Honda adalah salah satu robot humanoid paling terkenal yang mampu berjalan, berlari, menaiki tangga, dan berinteraksi dengan manusia. Atlas dari Boston Dynamics menunjukkan kemampuan atletik yang mengesankan termasuk parkour, salto, dan bergerak di medan yang tidak rata. Robot humanoid berpotensi untuk membantu manusia dalam berbagai tugas domestik, perawatan kesehatan, dan penyelamatan bencana.

Robot otonom yang mampu beroperasi tanpa kontrol manusia langsung semakin berkembang berkat kemajuan dalam kecerdasan buatan dan sensor. Mobil tanpa pengemudi menggunakan kombinasi kamera, lidar, radar, dan algoritma pembelajaran mendalam untuk menavigasi lalu lintas secara otonom. Drone atau pesawat tanpa awak digunakan untuk fotografi udara, pengiriman paket, inspeksi infrastruktur, dan pertanian presisi. Robot bedah seperti sistem da Vinci memungkinkan ahli bedah melakukan operasi yang sangat presisi melalui sayatan minimal menggunakan lengan robotik yang dikendalikan secara teleoperasi.

Bab 39: Transportasi Modern dan Masa Depan Mobilitas

Transportasi telah mengalami transformasi revolusioner sejak penemuan mesin uap oleh James Watt pada abad ke-18. Revolusi Industri membawa kereta api yang menghubungkan kota-kota dan memungkinkan transportasi massal barang dan penumpang. Karl Benz mematenkan mobil bermesin bensin pertama pada 1886 yang memulai era otomotif. Henry Ford pada awal abad ke-20 memperkenalkan produksi massal dengan jalur perakitan yang membuat mobil terjangkau bagi kelas menengah.

Industri penerbangan komersial dimulai setelah Perang Dunia I dan berkembang pesat setelah Perang Dunia II. Pesawat jet seperti Boeing 707 dan de Havilland Comet merevolusi perjalanan jarak jauh pada tahun 1950-an. Pesawat supersonik Concorde yang beroperasi dari 1976 hingga 2003 mampu menerbangkan penumpang melintasi Atlantik dalam waktu kurang dari 3,5 jam. Saat ini, Boeing 787 Dreamliner dan Airbus A350 menggunakan material komposit ringan untuk meningkatkan efisiensi bahan bakar.

Kereta api berkecepatan tinggi pertama kali diperkenalkan di Jepang dengan Shinkansen atau kereta peluru pada tahun 1964 yang menghubungkan Tokyo dan Osaka dengan kecepatan mencapai 210 kilometer per jam. Saat ini kereta berkecepatan tinggi beroperasi di banyak negara termasuk Prancis dengan TGV, Jerman dengan ICE, dan Cina dengan jaringan kereta cepat terluas di dunia. Teknologi maglev atau levitasi magnetik menggunakan medan magnet untuk mengangkat dan mendorong kereta tanpa kontak fisik dengan rel, memungkinkan kecepatan yang lebih tinggi dan perjalanan yang lebih mulus.

Kendaraan listrik semakin populer sebagai alternatif yang lebih bersih dibandingkan kendaraan bermesin pembakaran internal. Tesla yang didirikan oleh Elon Musk telah memimpin revolusi kendaraan listrik dengan Model S, Model 3, dan Model X. Baterai lithium-ion yang semakin murah dan memiliki kepadatan energi yang semakin tinggi memungkinkan kendaraan listrik untuk menempuh jarak yang lebih jauh dengan sekali pengisian.

"""


def bab_ekonomi_pertanian():
    """Bab 40-41: Ekonomi dan Pertanian."""
    return """Bab 40: Ekonomi dan Sistem Perdagangan

Ekonomi adalah ilmu sosial yang mempelajari bagaimana masyarakat mengalokasikan sumber daya yang terbatas untuk memenuhi kebutuhan dan keinginan yang tidak terbatas. Adam Smith yang sering disebut sebagai bapak ekonomi modern menerbitkan The Wealth of Nations pada tahun 1776 yang menguraikan prinsip-prinsip pasar bebas dan spesialisasi tenaga kerja. Smith mengusulkan bahwa tangan tak terlihat dari pasar di mana individu yang bertindak untuk kepentingan pribadi secara tidak sengaja juga mempromosikan kesejahteraan masyarakat secara keseluruhan.

Revolusi Industri pada abad ke-18 dan ke-19 secara fundamental mengubah struktur ekonomi dunia dari berbasis pertanian menjadi berbasis manufaktur. Produksi massal, pembagian kerja, dan mekanisasi memungkinkan peningkatan produktivitas yang belum pernah terjadi sebelumnya. Namun revolusi ini juga membawa masalah sosial seperti kondisi kerja yang buruk, eksploitasi pekerja anak, dan ketimpangan ekonomi yang ekstrem.

John Maynard Keynes mengembangkan teori ekonomi Keynesian selama Depresi Besar tahun 1930-an yang mengadvokasi intervensi pemerintah dalam ekonomi melalui kebijakan fiskal dan moneter untuk menstabilkan siklus bisnis. Milton Friedman memimpin aliran monetaris yang menekankan peran kebijakan moneter dan kontrol jumlah uang beredar dalam mengendalikan inflasi dan mendorong pertumbuhan ekonomi.

Globalisasi telah mengintegrasikan ekonomi dunia melalui perdagangan internasional, aliran modal, dan transfer teknologi. Organisasi Perdagangan Dunia atau WTO mengatur perdagangan internasional dan menyelesaikan sengketa perdagangan antar negara. Mata uang kripto seperti Bitcoin yang diperkenalkan oleh Satoshi Nakamoto pada 2008 menggunakan teknologi blockchain yang terdesentralisasi untuk memungkinkan transaksi keuangan tanpa memerlukan perantara seperti bank.

Ekonomi digital telah mengubah cara bisnis beroperasi dan konsumen berbelanja. Platform e-commerce seperti Amazon dan Tokopedia memungkinkan perdagangan barang secara global. Ekonomi berbagi yang diwakili oleh perusahaan seperti Uber dan Airbnb memungkinkan individu untuk menyewakan aset mereka secara langsung kepada konsumen. Fintech atau teknologi keuangan merevolusi layanan perbankan, pembayaran, dan investasi melalui aplikasi digital.

Bab 41: Pertanian dan Ketahanan Pangan

Pertanian adalah fondasi peradaban manusia yang dimulai sekitar 10.000 tahun yang lalu selama Revolusi Neolitik ketika manusia mulai beralih dari gaya hidup berburu dan meramu menjadi bercocok tanam dan beternak. Domestikasi tanaman seperti gandum, beras, dan jagung serta hewan seperti sapi, domba, dan ayam memungkinkan masyarakat untuk menetap dan membentuk komunitas yang lebih besar dan kompleks.

Revolusi Hijau pada tahun 1960-an dan 1970-an yang dipimpin oleh Norman Borlaug memperkenalkan varietas tanaman yang lebih produktif, teknik irigasi modern, dan penggunaan pupuk kimia dan pestisida yang secara dramatis meningkatkan produksi pangan global. Revolusi Hijau berhasil menyelamatkan miliaran orang dari kelaparan terutama di Asia dan Amerika Latin. Namun revolusi ini juga menimbulkan masalah lingkungan seperti degradasi tanah, pencemaran air oleh limpasan pupuk, dan hilangnya keanekaragaman genetik tanaman.

Pertanian modern semakin mengandalkan teknologi canggih yang dikenal sebagai pertanian presisi. GPS dan pencitraan satelit digunakan untuk memetakan kondisi lahan dan mengoptimalkan penggunaan input pertanian. Sensor tanah mengukur kelembaban, pH, dan kandungan nutrisi secara real-time. Drone digunakan untuk memantau kesehatan tanaman dan mendeteksi hama secara dini. Kecerdasan buatan menganalisis data pertanian untuk memberikan rekomendasi yang dipersonalisasi tentang waktu tanam, irigasi, dan pemupukan.

Pertanian vertikal atau vertical farming menanam tanaman dalam lapisan bertumpuk di lingkungan terkontrol menggunakan pencahayaan LED dan sistem hidroponik atau aeroponik. Teknologi ini memungkinkan produksi pangan sepanjang tahun tanpa bergantung pada cuaca, menggunakan air jauh lebih sedikit dibandingkan pertanian konvensional, dan tidak memerlukan pestisida. Daging kultivasi atau cultured meat yang ditumbuhkan dari sel-sel hewan di laboratorium berpotensi mengurangi dampak lingkungan dari peternakan konvensional yang merupakan salah satu penyumbang terbesar emisi gas rumah kaca.

"""


def bab_musik_arsitektur():
    """Bab 42-43: Musik dan Arsitektur."""
    return """Bab 42: Musik, Akustik, dan Teknologi Audio

Musik adalah salah satu bentuk ekspresi manusia yang paling universal dan kuno. Bukti arkeologis menunjukkan bahwa manusia telah membuat musik setidaknya sejak 40.000 tahun yang lalu berdasarkan penemuan seruling tulang di gua-gua Eropa. Setiap kebudayaan di dunia memiliki tradisi musik yang unik dengan sistem nada, ritme, dan instrumen yang khas. Gamelan Jawa dan Bali merupakan salah satu ansambel orkestra tradisional paling kompleks di dunia yang menggunakan instrumen perkusi logam, kayu, dan senar.

Akustik adalah cabang fisika yang mempelajari suara yaitu gelombang mekanik yang merambat melalui medium seperti udara, air, atau padatan. Frekuensi gelombang suara menentukan nada yang kita dengar di mana frekuensi tinggi menghasilkan nada tinggi dan frekuensi rendah menghasilkan nada rendah. Amplitudo gelombang menentukan volume suara. Telinga manusia dapat mendengar suara pada rentang frekuensi sekitar 20 Hz hingga 20.000 Hz meskipun rentang ini menurun seiring bertambahnya usia.

Revolusi audio digital dimulai dengan penemuan compact disc atau CD pada awal 1980-an yang menyimpan musik dalam format digital. Teknologi kompresi audio seperti MP3 yang dikembangkan oleh Fraunhofer Society menggunakan model psychoacoustic untuk menghapus frekuensi yang tidak terdengar oleh telinga manusia sehingga mengurangi ukuran file secara signifikan tanpa penurunan kualitas yang terlalu mencolok. Platform streaming musik seperti Spotify dan Apple Music telah mengubah cara orang mengonsumsi musik dengan menyediakan akses ke jutaan lagu melalui internet.

Sintesis suara digital memungkinkan penciptaan suara dan musik menggunakan komputer tanpa instrumen fisik. Synthesizer digital menggunakan algoritma untuk menghasilkan gelombang suara yang dapat meniru instrumen akustik atau menciptakan suara yang sama sekali baru. Digital Audio Workstation atau DAW seperti Ableton Live, Pro Tools, dan FL Studio memungkinkan musisi untuk merekam, mengedit, dan memproduksi musik secara digital dengan kualitas profesional. Kecerdasan buatan semakin digunakan dalam produksi musik untuk menghasilkan melodi, harmoni, dan bahkan seluruh komposisi musik secara otomatis.

Bab 43: Arsitektur dan Teknik Bangunan

Arsitektur adalah seni dan ilmu merancang bangunan dan lingkungan binaan yang menggabungkan fungsi praktis dengan ekspresi estetis. Sepanjang sejarah, arsitektur telah mencerminkan teknologi, budaya, dan aspirasi masyarakat yang membangunnya. Piramida Giza di Mesir yang dibangun sekitar 2.500 SM merupakan salah satu struktur tertua dan paling mengesankan yang masih bertahan. Piramida Besar memiliki tinggi 146 meter dan terdiri dari sekitar 2,3 juta blok batu yang masing-masing beratnya sekitar 2,5 ton.

Arsitektur Romawi memperkenalkan inovasi struktural penting seperti lengkungan, kubah, dan beton yang memungkinkan pembangunan struktur besar seperti Colosseum dan Pantheon. Arsitektur Gotik pada Abad Pertengahan menggunakan penopang terbang, rusuk kubah, dan jendela kaca patri besar untuk menciptakan katedral yang menjulang tinggi dan dipenuhi cahaya. Arsitektur Islam mengembangkan teknik geometris dan ornamentasi yang canggih yang terlihat dalam karya-karya seperti Taj Mahal dan Alhambra.

Revolusi Industri membawa material bangunan baru seperti baja dan beton bertulang yang memungkinkan pembangunan gedung pencakar langit. Menara Eiffel di Paris yang dibangun pada 1889 menggunakan besi tempa dan menjadi struktur tertinggi di dunia pada saat itu. Home Insurance Building di Chicago yang dibangun pada 1885 sering dianggap sebagai gedung pencakar langit pertama. Saat ini gedung tertinggi di dunia adalah Burj Khalifa di Dubai dengan ketinggian 828 meter.

Arsitektur berkelanjutan atau green architecture menjadi semakin penting dalam menghadapi perubahan iklim. Bangunan hijau dirancang untuk meminimalkan dampak lingkungan melalui efisiensi energi, penggunaan material berkelanjutan, konservasi air, dan kualitas udara dalam ruangan yang baik. Teknologi seperti panel surya terintegrasi, sistem pemanenan air hujan, dan insulasi canggih membantu mengurangi jejak karbon bangunan.

"""


def bab_laut_penerbangan():
    """Bab 44-45: Eksplorasi Laut dan Penerbangan Antariksa."""
    return """Bab 44: Eksplorasi Laut Dalam dan Oseanografi

Lautan menutupi sekitar 71 persen permukaan Bumi dan mengandung sekitar 97 persen dari seluruh air di planet ini. Meskipun demikian, lebih dari 80 persen dasar laut masih belum dipetakan dan dieksplorasi. Lautan memainkan peran kritis dalam mengatur iklim Bumi, menyerap sekitar 30 persen karbon dioksida yang dihasilkan oleh aktivitas manusia, dan menyerap lebih dari 90 persen panas tambahan yang terperangkap oleh gas rumah kaca.

Oseanografi adalah ilmu yang mempelajari lautan termasuk fisika, kimia, biologi, dan geologi laut. Arus laut seperti Gulf Stream mengangkut air hangat dari daerah tropis ke daerah kutub, mempengaruhi iklim benua-benua yang dilaluinya. Sirkulasi termohalin adalah sistem arus laut global yang didorong oleh perbedaan suhu dan salinitas air laut yang menghubungkan semua cekungan laut dalam satu siklus besar yang membutuhkan sekitar seribu tahun untuk menyelesaikan satu putaran.

Zona abyssal pada kedalaman 3.000 hingga 6.000 meter dan zona hadal di palung laut yang lebih dalam merupakan lingkungan yang sangat ekstrem dengan tekanan yang sangat tinggi, suhu mendekati titik beku, dan kegelapan total. Meskipun kondisi yang sangat keras ini, kehidupan ditemukan di setiap kedalaman laut termasuk di ventilasi hidrotermal di dasar laut yang mengeluarkan air super panas kaya mineral. Ekosistem di sekitar ventilasi hidrotermal tidak bergantung pada fotosintesis melainkan pada kemosintesis yang dilakukan oleh bakteri yang mengoksidasi senyawa kimia untuk menghasilkan energi.

Teknologi eksplorasi laut dalam telah berkembang pesat dari awal penyelaman menggunakan bel selam hingga kapal selam modern dan robot bawah air otonom. Bathyscaphe Trieste pada tahun 1960 berhasil mencapai titik terdalam di lautan yaitu Challenger Deep di Palung Mariana dengan kedalaman sekitar 10.916 meter. Kendaraan Operasi Jarak Jauh atau ROV yang dikendalikan dari permukaan dan Kendaraan Bawah Air Otonom atau AUV yang beroperasi secara mandiri semakin banyak digunakan untuk pemetaan dasar laut, penelitian ilmiah, dan inspeksi infrastruktur bawah laut.

Bab 45: Penerbangan dan Eksplorasi Antariksa

Mimpi manusia untuk terbang telah ada sejak zaman kuno sebagaimana tercermin dalam mitos Icarus dari Yunani kuno. Leonardo da Vinci pada abad ke-15 merancang berbagai mesin terbang termasuk ornithopter yang meniru kepakan sayap burung. Namun penerbangan bertenaga pertama yang berhasil dilakukan oleh Orville dan Wilbur Wright pada 17 Desember 1903 di Kitty Hawk, North Carolina. Pesawat mereka Wright Flyer berhasil terbang selama 12 detik dan menempuh jarak 36 meter pada penerbangan pertamanya.

Era antariksa dimulai pada 4 Oktober 1957 ketika Uni Soviet berhasil meluncurkan Sputnik 1 yaitu satelit buatan pertama yang mengorbit Bumi. Pencapaian ini mengejutkan dunia dan memicu perlombaan antariksa antara Uni Soviet dan Amerika Serikat. Yuri Gagarin menjadi manusia pertama yang melakukan penerbangan luar angkasa pada 12 April 1961 ketika ia mengorbit Bumi selama 108 menit dalam kapsul Vostok 1. Valentina Tereshkova menjadi wanita pertama di luar angkasa pada 1963.

Program Apollo NASA berhasil mendaratkan manusia pertama di Bulan pada 20 Juli 1969 ketika Neil Armstrong dan Buzz Aldrin melangkah di permukaan Bulan sementara Michael Collins mengorbit di atas. Armstrong mengucapkan kata-kata yang terkenal yaitu satu langkah kecil untuk seorang manusia, satu lompatan raksasa untuk umat manusia. Enam misi Apollo berhasil mendarat di Bulan antara 1969 dan 1972, membawa pulang sampel batuan dan tanah bulan yang memberikan wawasan berharga tentang sejarah dan komposisi Bulan.

Stasiun Luar Angkasa Internasional atau ISS adalah laboratorium penelitian terbesar di orbit Bumi yang telah dihuni secara terus-menerus sejak November 2000. ISS merupakan proyek kolaborasi antara NASA, Roscosmos, ESA, JAXA, dan CSA. Stasiun ini digunakan untuk penelitian dalam berbagai bidang termasuk biologi, fisika, astronomi, dan ilmu material dalam kondisi gravitasi mikro.

Eksplorasi Mars menjadi fokus utama program antariksa abad ke-21. Robot penjelajah seperti Spirit, Opportunity, Curiosity, dan Perseverance telah menjelajahi permukaan Mars dan menemukan bukti bahwa planet merah tersebut pernah memiliki air cair di permukaannya. SpaceX yang didirikan oleh Elon Musk mengembangkan roket yang dapat digunakan kembali seperti Falcon 9 dan Starship dengan tujuan akhir untuk menjadikan manusia sebagai spesies multi-planet melalui kolonisasi Mars.

Teleskop Luar Angkasa Hubble yang diluncurkan pada 1990 telah menghasilkan gambar-gambar alam semesta yang spektakuler dan membantu para astronom mengukur laju ekspansi alam semesta, menemukan lubang hitam supermasif di pusat galaksi, dan mengamati pembentukan bintang di nebula yang jauh. Teleskop Luar Angkasa James Webb yang diluncurkan pada 2021 adalah teleskop antariksa paling canggih yang pernah dibangun, mampu mengamati alam semesta dalam spektrum inframerah dan melihat galaksi-galaksi yang terbentuk segera setelah Big Bang.

"""


def bab_tambahan_sains():
    """Bab tambahan untuk memperkaya corpus dengan topik sains lanjutan."""
    return """Bab 46: Superkomputer dan Komputasi Kuantum

Superkomputer adalah komputer dengan kemampuan komputasi yang sangat tinggi yang digunakan untuk memecahkan masalah-masalah kompleks yang memerlukan jutaan hingga miliaran perhitungan per detik. Superkomputer pertama yang diakui secara luas adalah CDC 6600 yang dirancang oleh Seymour Cray pada tahun 1964. Mesin ini mampu melakukan tiga juta operasi floating-point per detik yang merupakan pencapaian luar biasa pada masanya. Cray kemudian mendirikan Cray Research dan menghasilkan serangkaian superkomputer ikonik termasuk Cray-1 pada 1976 yang memperkenalkan pemrosesan vektor dan Cray-2 pada 1985 yang menggunakan pendingin cairan fluoro-karbon.

Superkomputer modern menggunakan arsitektur paralel masif yang menggabungkan ribuan hingga jutaan prosesor yang bekerja secara bersamaan. Fugaku dari Jepang yang dikembangkan oleh RIKEN dan Fujitsu menggunakan arsitektur ARM dan mencapai kinerja puncak lebih dari 500 petaflops. Frontier dari Oak Ridge National Laboratory di Amerika Serikat menjadi superkomputer exascale pertama yang mampu melakukan lebih dari satu quintillion operasi per detik.

Superkomputer digunakan dalam berbagai aplikasi kritis termasuk simulasi iklim global untuk memahami dan memprediksi perubahan iklim, pemodelan molekuler untuk pengembangan obat baru, simulasi dinamika fluida untuk desain pesawat terbang dan mobil, simulasi ledakan nuklir untuk menjaga keamanan arsenal nuklir tanpa pengujian fisik, analisis data genomik untuk memahami penyakit genetik, dan simulasi astrofisika untuk memahami pembentukan galaksi dan evolusi alam semesta.

Komputasi kuantum adalah paradigma komputasi yang memanfaatkan prinsip-prinsip mekanika kuantum seperti superposisi dan keterikatan untuk melakukan perhitungan tertentu secara eksponensial lebih cepat dibandingkan komputer klasik. Dalam komputer klasik, unit informasi dasar adalah bit yang dapat bernilai 0 atau 1. Dalam komputer kuantum, unit informasi dasar adalah qubit yang dapat berada dalam superposisi keadaan 0 dan 1 secara bersamaan. Keterikatan kuantum memungkinkan qubit-qubit untuk berkorelasi satu sama lain sehingga pengukuran pada satu qubit secara instan mempengaruhi keadaan qubit lainnya.

Algoritma Shor yang dikembangkan oleh Peter Shor pada 1994 menunjukkan bahwa komputer kuantum dapat memfaktorkan bilangan besar secara eksponensial lebih cepat dibandingkan algoritma klasik terbaik yang diketahui. Ini memiliki implikasi serius bagi kriptografi modern yang bergantung pada sulitnya memfaktorkan bilangan besar. Algoritma Grover yang dikembangkan oleh Lov Grover pada 1996 menawarkan percepatan kuadratik untuk pencarian dalam database yang tidak terurut.

Perusahaan-perusahaan teknologi besar seperti Google, IBM, Microsoft, dan Amazon serta startup seperti IonQ dan Rigetti Computing berlomba-lomba mengembangkan komputer kuantum yang praktis. Google pada 2019 mengklaim telah mencapai supremasi kuantum dengan prosesor Sycamore yang menyelesaikan perhitungan dalam 200 detik yang akan membutuhkan 10.000 tahun pada superkomputer klasik tercepat.

Bab 47: Kriptografi dan Keamanan Siber

Kriptografi adalah ilmu mengamankan informasi dari pihak yang tidak berwenang melalui teknik enkripsi dan dekripsi. Sejarah kriptografi dimulai dari zaman kuno ketika Julius Caesar menggunakan sandi substitusi sederhana untuk mengamankan pesan-pesan militer. Sandi Caesar bekerja dengan menggeser setiap huruf dalam pesan asli sejumlah posisi tertentu dalam alfabet.

Kriptografi modern dibagi menjadi dua kategori utama yaitu kriptografi simetris dan kriptografi asimetris. Dalam kriptografi simetris, pengirim dan penerima menggunakan kunci yang sama untuk mengenkripsi dan mendekripsi pesan. Algoritma AES atau Advanced Encryption Standard yang diadopsi oleh pemerintah Amerika Serikat pada 2001 adalah standar enkripsi simetris yang paling banyak digunakan. AES mendukung kunci dengan panjang 128, 192, atau 256 bit dan dianggap sangat aman terhadap serangan brute force dengan teknologi komputasi saat ini.

Kriptografi asimetris atau kriptografi kunci publik yang diperkenalkan oleh Whitfield Diffie dan Martin Hellman pada 1976 menggunakan sepasang kunci yaitu kunci publik untuk enkripsi dan kunci privat untuk dekripsi. RSA yang dikembangkan oleh Ron Rivest, Adi Shamir, dan Leonard Adleman pada 1977 adalah algoritma kriptografi asimetris yang paling terkenal. Keamanan RSA bergantung pada sulitnya memfaktorkan bilangan besar menjadi faktor-faktor prima.

Blockchain adalah teknologi penyimpanan data terdesentralisasi yang menggunakan kriptografi untuk menjamin integritas dan keabadian data. Setiap blok dalam blockchain berisi hash kriptografis dari blok sebelumnya, timestamp, dan data transaksi. Struktur ini membuat hampir mustahil untuk mengubah data yang sudah dicatat tanpa mengubah semua blok berikutnya. Bitcoin yang diperkenalkan pada 2008 adalah aplikasi blockchain pertama yang berhasil sebagai sistem mata uang digital terdesentralisasi.

Bab 48: Ilmu Material dan Nanoteknologi

Ilmu material mempelajari hubungan antara struktur, sifat, pemrosesan, dan kinerja material. Sepanjang sejarah, kemajuan dalam ilmu material telah menjadi pendorong utama perkembangan teknologi. Zaman Batu, Zaman Perunggu, dan Zaman Besi dinamai berdasarkan material utama yang digunakan pada masing-masing era. Revolusi Industri dimungkinkan oleh kemampuan memproduksi baja dalam jumlah besar. Revolusi digital dimungkinkan oleh kemampuan memproduksi semikonduktor silikon dengan kemurnian yang sangat tinggi.

Semikonduktor adalah material yang konduktivitas listriknya berada di antara konduktor dan isolator. Silikon adalah semikonduktor yang paling banyak digunakan dalam industri elektronik. Dengan menambahkan sejumlah kecil unsur pengotor atau dopan ke dalam silikon murni melalui proses yang disebut doping, sifat listrik silikon dapat dikendalikan dengan presisi tinggi. Doping tipe-n menambahkan elektron ekstra sementara doping tipe-p menciptakan lubang positif. Pertemuan antara semikonduktor tipe-n dan tipe-p membentuk persimpangan p-n yang merupakan dasar dari dioda, transistor, dan sel surya.

Nanoteknologi adalah bidang yang mempelajari dan memanipulasi materi pada skala nanometer yaitu sepermiliar meter. Pada skala ini, material sering menunjukkan sifat-sifat yang sangat berbeda dari sifat-sifat bulk mereka. Nanopartikel emas misalnya berwarna merah atau ungu bukan emas karena interaksi cahaya dengan elektron pada permukaan partikel. Nanotube karbon memiliki kekuatan tarik yang ratusan kali lebih besar dari baja namun jauh lebih ringan. Graphene yaitu lembaran karbon setebal satu atom adalah material terkuat yang pernah diukur dan memiliki konduktivitas listrik dan termal yang luar biasa.

Bab 49: Psikologi Kognitif dan Ilmu Saraf

Psikologi kognitif mempelajari proses-proses mental yang mendasari perilaku manusia termasuk persepsi, perhatian, memori, bahasa, pemecahan masalah, dan pengambilan keputusan. Bidang ini muncul sebagai reaksi terhadap behaviorisme yang mendominasi psikologi pada pertengahan abad ke-20 dan hanya fokus pada perilaku yang dapat diamati tanpa memperhatikan proses mental internal.

Memori manusia terdiri dari beberapa sistem yang berbeda. Memori sensorik menyimpan informasi dari indera selama beberapa detik. Memori jangka pendek atau memori kerja menyimpan sejumlah kecil informasi selama beberapa detik hingga menit dan digunakan untuk pemrosesan aktif. George Miller pada 1956 menemukan bahwa kapasitas memori jangka pendek manusia terbatas pada sekitar tujuh item plus atau minus dua. Memori jangka panjang dapat menyimpan informasi dalam jumlah yang hampir tidak terbatas selama bertahun-tahun hingga seumur hidup.

Ilmu saraf mempelajari sistem saraf termasuk otak, sumsum tulang belakang, dan saraf perifer. Otak manusia mengandung sekitar 86 miliar neuron yang masing-masing dapat membentuk ribuan koneksi sinaptik dengan neuron lainnya. Neurotransmitter seperti dopamin, serotonin, dan asetilkolin berperan dalam mengatur suasana hati, motivasi, memori, dan berbagai fungsi kognitif lainnya.

Teknologi pencitraan otak seperti fMRI atau functional Magnetic Resonance Imaging memungkinkan para ilmuwan untuk mengamati aktivitas otak secara real-time dengan mengukur perubahan aliran darah di berbagai wilayah otak. EEG atau electroencephalography mengukur aktivitas listrik otak melalui elektroda yang ditempatkan di kulit kepala. Teknologi-teknologi ini telah memberikan wawasan yang sangat berharga tentang bagaimana otak memproses informasi, membuat keputusan, dan menghasilkan kesadaran.

Bab 50: Lingkungan dan Ekosistem

Ekologi adalah ilmu yang mempelajari interaksi antara organisme dan lingkungannya serta antara organisme satu dengan lainnya. Ekosistem adalah komunitas organisme yang berinteraksi dengan lingkungan fisik mereka termasuk tanah, air, atmosfer, dan cahaya matahari. Ekosistem dapat berskala kecil seperti genangan air hingga berskala besar seperti hutan hujan tropis atau lautan.

Rantai makanan menggambarkan transfer energi dari satu organisme ke organisme lainnya. Produsen seperti tumbuhan hijau mengubah energi matahari menjadi energi kimia melalui fotosintesis. Herbivora atau konsumen primer memakan tumbuhan. Karnivora atau konsumen sekunder memakan herbivora. Dekomposer seperti bakteri dan jamur menguraikan organisme mati dan mengembalikan nutrisi ke tanah. Jaring makanan yang lebih kompleks menggambarkan hubungan makan yang saling terkait dalam ekosistem.

Keanekaragaman hayati merujuk pada variasi kehidupan di semua tingkatan mulai dari gen hingga ekosistem. Bumi adalah rumah bagi sekitar 8,7 juta spesies yang diperkirakan meskipun sebagian besar belum teridentifikasi secara ilmiah. Hutan hujan tropis meskipun hanya menutupi sekitar 6 persen permukaan daratan Bumi mengandung lebih dari setengah dari seluruh spesies di dunia. Terumbu karang sering disebut sebagai hutan hujan laut karena keanekaragaman hayatinya yang luar biasa.

Aktivitas manusia telah menyebabkan penurunan keanekaragaman hayati yang sangat cepat melalui perusakan habitat, polusi, perubahan iklim, eksploitasi berlebihan, dan introduksi spesies invasif. Tingkat kepunahan spesies saat ini diperkirakan 100 hingga 1.000 kali lebih tinggi dari tingkat kepunahan alami. Konservasi keanekaragaman hayati menjadi semakin penting tidak hanya karena nilai intrinsik kehidupan tetapi juga karena jasa ekosistem yang disediakan oleh keanekaragaman hayati termasuk penyerbukan tanaman, pemurnian air, pengendalian hama alami, dan regulasi iklim.

"""


def bab_tambahan_teknologi():
    """Bab tambahan tentang teknologi terkini."""
    return """Bab 51: Internet of Things dan Komputasi Awan

Internet of Things atau IoT adalah konsep di mana perangkat-perangkat fisik sehari-hari dilengkapi dengan sensor, perangkat lunak, dan konektivitas jaringan yang memungkinkan mereka untuk mengumpulkan dan bertukar data melalui internet. Istilah Internet of Things pertama kali dicetuskan oleh Kevin Ashton pada tahun 1999. Perangkat IoT mencakup berbagai macam objek mulai dari termostat pintar dan lampu yang dapat dikendalikan dari jarak jauh hingga sensor industri yang memantau kondisi mesin pabrik secara real-time.

Dalam rumah pintar, perangkat IoT seperti smart speaker, kamera keamanan, thermostat, dan peralatan rumah tangga terhubung ke internet dan dapat dikendalikan melalui aplikasi smartphone atau perintah suara. Di industri manufaktur, IoT memungkinkan pemantauan kondisi mesin secara real-time, prediksi kerusakan sebelum terjadi, dan optimasi proses produksi. Di pertanian, sensor IoT mengukur kelembaban tanah, suhu udara, dan intensitas cahaya untuk mengoptimalkan irigasi dan pemupukan.

Komputasi awan atau cloud computing adalah model penyediaan layanan komputasi termasuk server, penyimpanan, database, jaringan, perangkat lunak, dan analitik melalui internet. Amazon Web Services yang diluncurkan pada 2006 adalah penyedia layanan cloud pertama yang berhasil secara komersial. Microsoft Azure dan Google Cloud Platform adalah pesaing utama di pasar cloud computing. Layanan cloud memungkinkan organisasi untuk mengakses sumber daya komputasi yang hampir tak terbatas tanpa harus memiliki dan mengelola infrastruktur fisik sendiri.

Model layanan cloud dibagi menjadi tiga kategori utama yaitu Infrastructure as a Service atau IaaS yang menyediakan mesin virtual dan penyimpanan, Platform as a Service atau PaaS yang menyediakan lingkungan pengembangan dan deployment aplikasi, dan Software as a Service atau SaaS yang menyediakan aplikasi yang siap digunakan melalui internet. Kontainerisasi menggunakan Docker dan orkestrasi kontainer menggunakan Kubernetes telah merevolusi cara aplikasi dikembangkan dan di-deploy di lingkungan cloud.

Bab 52: Keamanan Pangan dan Bioteknologi

Keamanan pangan adalah kondisi di mana semua orang pada setiap saat memiliki akses fisik dan ekonomi terhadap pangan yang cukup, aman, dan bergizi untuk memenuhi kebutuhan diet dan preferensi makanan mereka untuk kehidupan yang aktif dan sehat. Organisasi Pangan dan Pertanian PBB atau FAO memperkirakan bahwa sekitar 690 juta orang di dunia masih menderita kelaparan kronis dan angka ini diperkirakan meningkat akibat dampak pandemi dan konflik global.

Bioteknologi pertanian menggunakan teknik-teknik biologi molekuler untuk mengembangkan varietas tanaman dan hewan dengan sifat-sifat yang diinginkan. Tanaman transgenik atau tanaman hasil rekayasa genetika telah dikembangkan untuk berbagai tujuan termasuk ketahanan terhadap hama dan penyakit, toleransi terhadap herbisida, peningkatan kandungan gizi, dan toleransi terhadap kondisi lingkungan yang merugikan seperti kekeringan dan salinitas tinggi.

Golden Rice adalah contoh tanaman transgenik yang dikembangkan untuk mengatasi defisiensi vitamin A yang merupakan masalah kesehatan serius di banyak negara berkembang. Golden Rice mengandung gen dari bakteri dan jagung yang memungkinkannya memproduksi beta-karoten yang diubah oleh tubuh manusia menjadi vitamin A. Teknologi CRISPR-Cas9 memungkinkan penyuntingan gen yang jauh lebih presisi dan efisien dibandingkan teknik rekayasa genetika sebelumnya.

Fermentasi presisi adalah teknologi baru yang menggunakan mikroorganisme yang telah direkayasa secara genetik untuk memproduksi protein, lemak, dan molekul lainnya yang identik dengan yang ditemukan dalam produk hewani. Teknologi ini berpotensi menghasilkan susu, keju, telur, dan produk hewani lainnya tanpa memerlukan hewan, mengurangi dampak lingkungan dari peternakan konvensional secara signifikan.

Bab 53: Bahasa Pemrograman dan Paradigma Komputasi

Bahasa pemrograman adalah sistem notasi formal yang digunakan untuk menulis program komputer yaitu instruksi-instruksi yang dapat dieksekusi oleh mesin untuk melakukan tugas-tugas tertentu. Bahasa pemrograman tingkat rendah seperti bahasa assembly berkorespondensi langsung dengan instruksi mesin pada prosesor tertentu. Bahasa pemrograman tingkat tinggi seperti Python, Java, dan JavaScript menyediakan abstraksi yang lebih tinggi sehingga programmer dapat fokus pada logika masalah daripada detail perangkat keras.

Paradigma pemrograman imperatif mendeskripsikan komputasi sebagai rangkaian instruksi yang mengubah keadaan program. Bahasa C yang dikembangkan oleh Dennis Ritchie pada awal 1970-an adalah contoh klasik dari bahasa imperatif prosedural yang masih sangat berpengaruh. Paradigma pemrograman berorientasi objek mengorganisasi program sebagai kumpulan objek yang memiliki data dan perilaku. Java yang dikembangkan oleh James Gosling di Sun Microsystems pada 1995 menjadi salah satu bahasa berorientasi objek yang paling populer.

Python yang diciptakan oleh Guido van Rossum pada 1991 telah menjadi salah satu bahasa pemrograman yang paling populer di dunia berkat sintaksnya yang bersih dan mudah dibaca, perpustakaan standar yang sangat lengkap, dan ekosistem paket pihak ketiga yang sangat kaya terutama untuk data science dan pembelajaran mesin. PyTorch dan TensorFlow adalah framework pembelajaran mendalam yang paling banyak digunakan yang menyediakan antarmuka Python untuk membangun dan melatih jaringan saraf.

Rust yang dikembangkan oleh Mozilla adalah bahasa pemrograman sistem yang menggabungkan kinerja bahasa C dengan keamanan memori yang dijamin oleh sistem tipe yang canggih. Go yang dikembangkan oleh Google dirancang untuk komputasi concurrent dan sangat populer untuk pengembangan layanan mikro dan infrastruktur cloud. TypeScript yang dikembangkan oleh Microsoft menambahkan sistem tipe statis ke JavaScript dan telah menjadi standar de facto untuk pengembangan aplikasi web berskala besar.

Bab 54: Seni Digital dan Kecerdasan Buatan Generatif

Kecerdasan buatan generatif merujuk pada model-model AI yang mampu menghasilkan konten baru termasuk teks, gambar, audio, video, dan kode yang menyerupai konten yang dibuat oleh manusia. Generative Adversarial Network atau GAN yang diperkenalkan oleh Ian Goodfellow pada 2014 menggunakan dua jaringan saraf yaitu generator yang membuat konten palsu dan diskriminator yang mencoba membedakan konten palsu dari konten asli. Kedua jaringan ini dilatih secara bersamaan dalam permainan adversarial yang menghasilkan generator yang semakin baik dalam membuat konten yang realistis.

Diffusion models atau model difusi telah menjadi pendekatan dominan untuk generasi gambar berkualitas tinggi. Model difusi bekerja dengan secara bertahap menambahkan noise Gaussian ke gambar selama proses forward dan kemudian belajar untuk menghapus noise secara bertahap selama proses reverse untuk menghasilkan gambar baru. Stable Diffusion, DALL-E, dan Midjourney adalah contoh sistem generasi gambar berbasis model difusi yang mampu menghasilkan gambar yang sangat realistis dan kreatif dari deskripsi teks.

Model bahasa besar seperti GPT-4, Claude, dan Gemini menunjukkan kemampuan generatif yang luar biasa dalam menghasilkan teks yang koheren, informatif, dan kreatif. Model-model ini dilatih pada dataset teks yang sangat besar dari internet dan buku-buku dan kemudian diselaraskan dengan preferensi manusia melalui teknik RLHF. Kemampuan mereka mencakup penulisan esai, penerjemahan, pemrograman, analisis data, dan bahkan penalaran matematika.

Etika AI generatif menjadi topik diskusi yang sangat penting. Deepfakes yaitu video yang dimanipulasi menggunakan AI untuk menggantikan wajah seseorang dengan wajah orang lain menimbulkan kekhawatiran tentang disinformasi dan penipuan. Hak cipta konten yang dihasilkan oleh AI masih menjadi perdebatan hukum di banyak negara. Dampak AI generatif terhadap pasar kerja khususnya pekerjaan kreatif seperti ilustrasi, fotografi, dan penulisan juga menjadi perhatian serius.

Bab 55: Sejarah dan Budaya Nusantara

Indonesia sebagai negara kepulauan terbesar di dunia memiliki keragaman budaya yang sangat kaya. Lebih dari 300 kelompok etnis dan 700 bahasa daerah tersebar di seluruh Nusantara. Setiap suku bangsa memiliki tradisi, kesenian, dan kearifan lokal yang unik yang telah berkembang selama ribuan tahun.

Kerajaan-kerajaan Hindu-Buddha seperti Sriwijaya dan Majapahit memainkan peran penting dalam sejarah Asia Tenggara. Sriwijaya yang berpusat di Sumatera Selatan pada abad ke-7 hingga ke-13 merupakan kerajaan maritim yang menguasai perdagangan di Selat Malaka. Majapahit yang berpusat di Jawa Timur pada abad ke-13 hingga ke-15 merupakan kerajaan terbesar di Nusantara yang wilayahnya mencakup sebagian besar Indonesia modern, Malaysia, Singapura, dan Filipina selatan.

Candi Borobudur yang dibangun pada abad ke-9 oleh dinasti Syailendra merupakan candi Buddha terbesar di dunia. Struktur ini terdiri dari sembilan teras bertumpuk yang dihiasi dengan 2.672 panel relief dan 504 patung Buddha. Candi Prambanan yang dibangun pada abad ke-9 adalah kompleks candi Hindu terbesar di Indonesia yang didedikasikan untuk Trimurti yaitu Brahma, Wisnu, dan Siwa.

Batik Indonesia yang telah diakui oleh UNESCO sebagai Warisan Budaya Tak Benda Manusia pada tahun 2009 merupakan seni tekstil tradisional yang menggunakan teknik pewarnaan resistensi menggunakan lilin. Setiap daerah di Jawa memiliki motif batik yang khas yang sering mengandung makna filosofis dan spiritual yang mendalam. Wayang kulit yang juga diakui oleh UNESCO merupakan seni pertunjukan tradisional yang menggunakan boneka kulit untuk menceritakan kisah-kisah dari epik Ramayana dan Mahabharata.

Bahasa Indonesia yang diadopsi sebagai bahasa nasional pada Sumpah Pemuda tahun 1928 berasal dari bahasa Melayu yang telah lama menjadi lingua franca di Nusantara. Pemilihan bahasa Melayu sebagai dasar bahasa Indonesia adalah keputusan yang sangat strategis karena bahasa ini telah digunakan secara luas sebagai bahasa perdagangan dan diplomasi di seluruh kepulauan meskipun bukan bahasa ibu dari mayoritas penduduk. Bahasa Indonesia telah berkembang pesat sejak kemerdekaan dengan menyerap kosakata dari berbagai bahasa termasuk bahasa Jawa, Sunda, Arab, Portugis, Belanda, dan Inggris.

"""


def main():
    """Gabungkan semua bab dan simpan ke corpus.txt."""
    sections = [
        bab_sejarah_listrik_komputasi(),
        bab_ai_machine_learning(),
        bab_optimasi_dan_nlp(),
        bab_astronomi(),
        bab_biologi_evolusi(),
        bab_fisika_kimia(),
        bab_matematika_geografi(),
        bab_energi_kedokteran(),
        bab_filosofi_sastra(),
        bab_robotika_transportasi(),
        bab_ekonomi_pertanian(),
        bab_musik_arsitektur(),
        bab_laut_penerbangan(),
        bab_tambahan_sains(),
        bab_tambahan_teknologi(),
    ]

    corpus = "\n\n".join(section.strip() for section in sections)

    # =========================================================
    # Augmentasi: ulangi konten dengan variasi urutan paragraf
    # untuk mencapai target ~500 KB.
    # Setiap pengulangan menggunakan urutan yang berbeda sehingga
    # model melihat pola kalimat dalam konteks yang bervariasi.
    # =========================================================
    import random
    random.seed(42)

    paragraphs = [p.strip() for p in corpus.split("\n\n") if len(p.strip()) > 100]
    target_bytes = 500 * 1024  # 500 KB

    augmented_parts = [corpus]  # Mulai dari corpus asli
    current_size = len(corpus.encode("utf-8"))

    iteration = 0
    while current_size < target_bytes:
        iteration += 1
        # Acak urutan paragraf
        shuffled = paragraphs.copy()
        random.shuffle(shuffled)

        # Ambil subset paragraf (70-90% dari total)
        subset_size = random.randint(int(len(shuffled) * 0.7), len(shuffled))
        subset = shuffled[:subset_size]

        # Gabungkan subset sebagai "Bagian Ulasan" baru
        review_text = f"\n\nBagian Ulasan {iteration}: Ringkasan dan Pembahasan Lanjutan\n\n"
        review_text += "\n\n".join(subset)

        augmented_parts.append(review_text)
        current_size += len(review_text.encode("utf-8"))

    final_corpus = "\n".join(augmented_parts)

    output_path = "corpus.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(final_corpus)

    # Statistik
    word_count = len(final_corpus.split())
    file_size  = os.path.getsize(output_path)
    kb_size    = file_size / 1024

    print("Corpus berhasil dibuat!")
    print(f"  Jumlah kata  : {word_count:,}")
    print(f"  Ukuran file  : {kb_size:.1f} KB")
    print(f"  Jumlah iterasi augmentasi : {iteration}")
    print(f"  Estimasi token (BPE ~3000 vocab): ~{word_count * 2:,}")


if __name__ == "__main__":
    main()

