# -*- coding: utf-8 -*-
"""App Store Connect copy for the 11 app languages that had no store localization (Dutch had only an accidental English copy), plus Malay (store and website only).
Source: the en-US 1.0.5 listing in App Store Connect, rebuilt on 2026-12-02 evening around the promo film lines (section heads match the homepage). Effect and tab names stay in English, as in the app.
"""
import json, os

SITE = "https://maki-site.onrender.com"
L = {}

L["nl-NL"] = dict(asc="네덜란드어", path="/nl/",
subtitle="Je navigator voor live sets",
promo="Geen timer, recorder of effectunit mee te sjouwen. Resterende tijd, setopbouw, FX en masteropname in één app op je telefoon. maki, je navigator voor live sets.",
keywords="set,timetable,line-up,aftellen,effecten,mixer,opname,booth,opbouw,bpm,echo,reverb,dj-set",
whats_new="""Nieuwe FX zoals op een mixer
• 18 effecten op vijf tabbladen: DELAY, REVERB, MOD, FILTER en GLITCH.
• Nieuwe effecten: Shift Echo, Multi Tap, Space en Chorus.
• Delay met vijf karakters (Tape, BBD, Hi-Fi, Clean en Ghost); reverb en echo's klinken voller en zachter.
• Kies een effect en de beat, en speel met LEVEL/DEPTH, TAP en de grote ON-pad.
• Beatpads om vast te houden voor snelle fills, plus een optioneel tweede effect in serie.
• Effectkaarten leggen elk geluid uit, en een korte rondleiding laat je de eerste keer alles zien.

Makkelijker de mixer instellen
• Een stappenplan met afbeeldingen om een Xone:96 aan te sluiten, en een snelle check bij elke verbinding.
• Een korte check voor elke opname, met een hint als er geen mastersignaal binnenkomt.
• Verbeteringen voor MUTE ALL en de verbinding.

Timetable
• Start een opgeslagen timetable vanaf nu, of houd de geplande tijden aan.
• Groter scherm met de timetable op opengevouwen toestellen.""",
description="""Laat de timer, de recorder en de effectunit thuis. maki zet je resterende tijd, setopbouw en timetable op één scherm, en als je je mixer via USB aansluit, regelt het ook FX en masteropname, allemaal vanaf je telefoon. Je navigator voor live sets op iPhone, iPad en iPhone Duo.

Resterende tijd, in één oogopslag.
• Zie de resterende tijd van je set en van het huidige deel op een grote ring met aftelling.
• Stel de lengte van je set in met één tik: presets van 60, 90, 120 en 240 minuten.
• Zie het weer en de tijden van zonsopkomst en zonsondergang op het timerscherm.

Plan je set, deel voor deel.
• Verdeel de ring in intro, opbouw, piek en afsluiting, en sleep om de delen aan te passen.
• Begin met een open indeling van 4 delen en pas een genresuggestie toe wanneer je wilt.

FX, zonder effectunit.
• 18 effecten op vijf tabbladen: DELAY, REVERB, MOD, FILTER en GLITCH.
• DELAY: Delay met de modi Tape, BBD, Hi-Fi, Clean en Ghost, plus Echo, Dub Echo, Shift Echo, Multi Tap en Digi Echo.
• REVERB: Reverb met negen ruimtes, van Room en Plate tot Shimmer en Spring, plus Space voor lange sferen die de beat volgen.
• MOD: Chorus, Flanger en Phaser. FILTER: Filter, Drive, Crush en Comp. GLITCH: Roll, Grain en FX-ONE.
• Bedien ze zoals de effectsectie van een mixer: effect, beat, level, TAP en ON/OFF.
• Kies van 1/4 tot 4 beats, en gebruik X-PAD om een effect alleen te laten werken zolang je het vasthoudt.
• Stel waarden zoals feedback en mix fijn af, en voeg een tweede effect in serie toe.
• Bij elk effect legt een kaart uit hoe het klinkt en wanneer je het gebruikt, en de eerste keer leidt een stappenplan je rond.

Opnemen, zonder recorder.
• Neem de masteruitgang van je mixer op, inclusief FX, als WAV-bestand van 48 kHz/24-bit.
• Volg de opname met een live golfvorm van de laatste 30 seconden, een overzicht van de hele set en een ingangsniveaumeter.
• Plaats markeringen tijdens het opnemen en vergrendel het scherm.

Groot genoeg om in de booth te lezen.
• Op iPad en een opengevouwen iPhone Duo schakelt maki over op grotere indelingen met de timetable.
• Dichtgevouwen toont iPhone Duo de timer nog steeds op het buitenscherm.
• Het scherm blijft aan zolang maki actief is.

Settijden volgen de timetable.
• Beheer alle DJ's en tijdsloten van de line-up op één tijdlijn.
• Start de livemodus en de hele line-up schuift mee naar het moment waarop je tikt.
• De volgende DJ en het wisselmoment staan altijd in beeld, en je kunt automatisch laten starten op de geplande tijd.
• De timetable is beschikbaar op iPad en op een opengevouwen iPhone Duo.

Mixerverbinding
• maki herkent je mixer zodra je hem via USB aansluit.
• De eerste keer leidt een stappenplan met afbeeldingen je door de installatie; daarna controleer je alles op één scherm.
• De aangesloten mixer en het signaalpad staan bovenaan elk scherm.

Ondersteunde mixers
FX en opnemen werken met een Allen & Heath Xone:96 die via USB is aangesloten. Ondersteuning voor meer mixers is gepland.
maki is gratis te downloaden. maki Pro is een eenmalige aankoop.

Website: {site}
Contact: admin@trailmagic.co.kr""")

L["de-DE"] = dict(asc="독일어", path="/de/",
subtitle="Dein Navigator für Live-Sets",
promo="Kein Timer, Recorder oder Effektgerät im Gepäck. Restzeit, Set-Ablauf, FX und Master-Aufnahme in einer App auf deinem Handy. maki, dein Navigator für Live-Sets.",
keywords="set,timetable,lineup,countdown,effekte,mischpult,aufnahme,mixer,booth,ablauf,bpm,echo,reverb",
whats_new="""Neue FX im Mischpult-Stil
• 18 Effekte auf fünf Tabs: DELAY, REVERB, MOD, FILTER und GLITCH.
• Neue Effekte: Shift Echo, Multi Tap, Space und Chorus.
• Delay mit fünf Charakteren (Tape, BBD, Hi-Fi, Clean und Ghost); Reverb und Echos klingen voller und weicher.
• Effekt wählen, Beat einstellen und mit LEVEL/DEPTH, TAP und dem großen ON-Pad spielen.
• Beat-Pads zum Halten für schnelle Fills, dazu optional ein zweiter Effekt in Reihe.
• Effektkarten erklären jeden Sound, und eine kurze Tour zeigt dir beim ersten Mal alles.

Einfacheres Mischpult-Setup
• Bildanleitung zum Anschließen eines Xone:96 und ein kurzer Check bei jeder Verbindung.
• Ein kurzer Check vor jeder Aufnahme, mit Hinweis, wenn kein Master-Signal ankommt.
• Korrekturen für MUTE ALL und die Verbindung.

Timetable
• Eine gespeicherte Timetable ab sofort starten oder die geplanten Zeiten behalten.
• Größeres Layout mit Timetable auf aufgeklappten Geräten.""",
description="""Lass Timer, Recorder und Effektgerät zu Hause. maki zeigt Restzeit, Set-Ablauf und Timetable auf einem Bildschirm, und wenn du dein Mischpult per USB anschließt, übernimmt es auch FX und Master-Aufnahme, alles von deinem Handy aus. Dein Navigator für Live-Sets auf iPhone, iPad und iPhone Duo.

Restzeit, auf einen Blick.
• Restzeit des Sets und des aktuellen Abschnitts auf einem großen Ring mit Countdown.
• Setlänge mit einem Tipp einstellen: Presets für 60, 90, 120 und 240 Minuten.
• Wetter sowie Sonnenauf- und -untergang am Standort direkt auf dem Timer-Bildschirm.

Plane dein Set, Abschnitt für Abschnitt.
• Teile den Ring in Intro, Aufbau, Höhepunkt und Outro und passe die Abschnitte per Ziehen an.
• Starte mit einem offenen Format aus 4 Abschnitten und übernimm Genre-Vorschläge, wann immer du willst.

FX, ohne Effektgerät.
• 18 Effekte auf fünf Tabs: DELAY, REVERB, MOD, FILTER und GLITCH.
• DELAY: Delay mit den Modi Tape, BBD, Hi-Fi, Clean und Ghost sowie Echo, Dub Echo, Shift Echo, Multi Tap und Digi Echo.
• REVERB: Reverb mit neun Räumen von Room und Plate bis Shimmer und Spring, dazu Space für lange Flächen, die dem Beat folgen.
• MOD: Chorus, Flanger und Phaser. FILTER: Filter, Drive, Crush und Comp. GLITCH: Roll, Grain und FX-ONE.
• Bedienung wie an der Effektsektion eines Mischpults: Effekt, Beat, Level, TAP und ON/OFF.
• Beats von 1/4 bis 4 wählen; mit X-PAD wirkt ein Effekt nur, solange du drückst.
• Werte wie Feedback und Mix fein einstellen und einen zweiten Effekt in Reihe hinzufügen.
• Zu jedem Effekt erklärt eine Karte den Sound und den Einsatz, und beim ersten Mal führt dich eine Schritt-für-Schritt-Anleitung herum.

Aufnahme, ohne Recorder.
• Nimm den Master-Ausgang deines Mischpults samt FX als WAV-Datei mit 48 kHz/24 Bit auf.
• Verfolge die Aufnahme mit einer Live-Wellenform der letzten 30 Sekunden, einer Übersicht über das ganze Set und einer Eingangspegelanzeige.
• Setze während der Aufnahme Marker und sperre den Bildschirm.

Auch in der DJ-Booth gut lesbar.
• Auf dem iPad und einem aufgeklappten iPhone Duo wechselt maki zu größeren Layouts mit der Timetable.
• Zugeklappt zeigt das iPhone Duo den Timer weiterhin auf dem Außendisplay.
• Der Bildschirm bleibt an, solange maki aktiv ist.

Set-Zeiten folgen der Timetable.
• Alle DJs und Slots des Line-ups auf einer Zeitleiste verwalten.
• Starte den Live-Modus, und das ganze Line-up richtet sich nach dem Moment deines Tippens neu aus.
• Der nächste DJ und die Wechselzeit sind immer sichtbar; optional startet die Timetable automatisch zur geplanten Zeit.
• Die Timetable gibt es auf dem iPad und auf einem aufgeklappten iPhone Duo.

Mischpult-Verbindung
• maki erkennt dein Mischpult, sobald du es per USB anschließt.
• Beim ersten Mal führt dich eine illustrierte Anleitung Schritt für Schritt durch das Setup, danach prüfst du alles auf einem Bildschirm.
• Verbundenes Mischpult und Signalweg stehen oben auf jedem Bildschirm.

Unterstützte Mischpulte
FX und Aufnahme funktionieren mit einem per USB angeschlossenen Allen & Heath Xone:96. Weitere Mischpulte sind geplant.
maki ist kostenlos. maki Pro ist ein Einmalkauf.

Website: {site}
Kontakt: admin@trailmagic.co.kr""")

L["it"] = dict(asc="이탈리아어", path="/it/",
subtitle="Il tuo navigatore di set live",
promo="Niente timer, registratore o multieffetto da portare. Tempo rimanente, flusso del set, FX e registrazione del master in un'app sul telefono. maki, navigatore di set live.",
keywords="set,programma,line-up,conto alla rovescia,effetti,mixer,registrazione,consolle,flusso,bpm,echo",
whats_new="""Nuovi FX in stile mixer
• 18 effetti in cinque schede: DELAY, REVERB, MOD, FILTER e GLITCH.
• Nuovi effetti: Shift Echo, Multi Tap, Space e Chorus.
• Delay con cinque caratteri (Tape, BBD, Hi-Fi, Clean e Ghost); riverbero ed eco più pieni e morbidi.
• Scegli un effetto e il beat, poi suonalo con LEVEL/DEPTH, TAP e il grande pad ON.
• Pad di beat da tenere premuti per fill veloci, più un secondo effetto in serie facoltativo.
• Le schede degli effetti spiegano ogni suono e un breve tour ti guida la prima volta.

Collegamento del mixer più semplice
• Guida illustrata per collegare un Xone:96 e un controllo rapido a ogni collegamento.
• Un breve controllo prima di ogni registrazione, con un suggerimento se non arriva il segnale master.
• Correzioni per MUTE ALL e il collegamento.

Programma
• Avvia un programma salvato da adesso o mantieni gli orari previsti.
• Layout più ampio con il programma sui dispositivi aperti.""",
description="""Lascia a casa timer, registratore e multieffetto. maki mostra tempo rimanente, flusso del set e programma in un'unica schermata e, quando colleghi il mixer via USB, gestisce anche FX e registrazione del master, tutto dal telefono. Il tuo navigatore di set live per iPhone, iPad e iPhone Duo.

Il tempo rimanente, a colpo d'occhio.
• Il tempo rimanente del set e del segmento attuale su un grande anello con conto alla rovescia.
• Imposta la durata con un tocco: preset da 60, 90, 120 e 240 minuti.
• Meteo, alba e tramonto del luogo in cui ti trovi nella schermata del timer.

Pianifica il set, sezione per sezione.
• Dividi l'anello in intro, crescita, picco e finale e regola i segmenti trascinando.
• Parti da un formato aperto di 4 segmenti e applica un suggerimento per genere quando vuoi.

FX, senza multieffetto.
• 18 effetti in cinque schede: DELAY, REVERB, MOD, FILTER e GLITCH.
• DELAY: Delay con modalità Tape, BBD, Hi-Fi, Clean e Ghost, più Echo, Dub Echo, Shift Echo, Multi Tap e Digi Echo.
• REVERB: Reverb con nove ambienti, da Room e Plate a Shimmer e Spring, più Space per atmosfere lunghe che seguono il beat.
• MOD: Chorus, Flanger e Phaser. FILTER: Filter, Drive, Crush e Comp. GLITCH: Roll, Grain e FX-ONE.
• Si usano come la sezione effetti di un mixer: effetto, beat, livello, TAP e ON/OFF.
• Scegli da 1/4 a 4 beat e usa X-PAD per applicare un effetto solo finché lo tieni premuto.
• Regola valori come feedback e mix, e aggiungi un secondo effetto in serie.
• Ogni effetto ha una scheda che ne spiega il suono e quando usarlo, e la prima volta una guida passo passo ti accompagna.

Registrazione, senza registratore.
• Registra l'uscita master del mixer, FX compresi, in un file WAV a 48 kHz/24 bit.
• Segui la registrazione con una forma d'onda live degli ultimi 30 secondi, una panoramica dell'intero set e un indicatore del livello d'ingresso.
• Aggiungi marker durante la registrazione e blocca lo schermo.

Abbastanza grande da leggere in consolle.
• Su iPad e su iPhone Duo aperto, maki passa a layout più grandi con il programma.
• Da chiuso, iPhone Duo mostra comunque il timer sullo schermo esterno.
• Lo schermo resta acceso finché maki è attivo.

Gli orari seguono il programma.
• Gestisci DJ e slot della line-up su un'unica timeline.
• Avvia la modalità live e l'intera line-up si riallinea al momento del tuo tocco.
• Il prossimo DJ e l'orario del cambio sono sempre in vista, e puoi scegliere l'avvio automatico all'orario previsto.
• Il programma è disponibile su iPad e su iPhone Duo aperto.

Collegamento del mixer
• maki riconosce il mixer appena lo colleghi via USB.
• La prima volta una guida illustrata passo passo ti accompagna nella configurazione; poi controlli tutto in una schermata.
• Mixer collegato e percorso del segnale sempre in cima a ogni schermata.

Mixer supportati
FX e registrazione funzionano con un Allen & Heath Xone:96 collegato via USB. È previsto il supporto per altri mixer.
maki si scarica gratis. maki Pro è un acquisto unico.

Sito web: {site}
Contatti: admin@trailmagic.co.kr""")

L["pt-BR"] = dict(asc="포르투갈어(브라질)", path="/pt-br/",
subtitle="Seu copiloto para sets ao vivo",
promo="Sem timer, gravador ou multiefeitos na bagagem. Tempo restante, fluxo do set, FX e gravação do master em um só app no seu celular. maki, seu copiloto para sets ao vivo.",
keywords="set,programação,line-up,contagem regressiva,efeitos,mixer,gravação,cabine,fluxo,bpm,echo",
whats_new="""Novos FX no estilo de mixer
• 18 efeitos em cinco abas: DELAY, REVERB, MOD, FILTER e GLITCH.
• Novos efeitos: Shift Echo, Multi Tap, Space e Chorus.
• Delay com cinco timbres (Tape, BBD, Hi-Fi, Clean e Ghost); reverb e ecos mais encorpados e suaves.
• Escolha um efeito e a batida, e toque com LEVEL/DEPTH, TAP e o pad ON grande.
• Pads de batida para segurar e fazer viradas rápidas, além de um segundo efeito em série opcional.
• Cartões explicam cada efeito, e um tour rápido mostra tudo na primeira vez.

Conexão do mixer mais fácil
• Guia ilustrado para conectar um Xone:96 e uma checagem rápida a cada conexão.
• Uma checagem curta antes de cada gravação, com um aviso quando não chega sinal do master.
• Correções no MUTE ALL e na conexão.

Programação
• Comece uma programação salva a partir de agora ou mantenha os horários previstos.
• Layout maior com a programação em aparelhos abertos.""",
description="""Deixe o timer, o gravador e o multiefeitos em casa. O maki mostra o tempo restante, o fluxo do set e a programação em uma só tela e, quando você conecta o mixer por USB, cuida também dos FX e da gravação do master, tudo pelo celular. Seu copiloto para sets ao vivo no iPhone, iPad e iPhone Duo.

O tempo restante, num relance.
• Veja o tempo restante do set e do trecho atual em um anel grande com contagem regressiva.
• Defina a duração com um toque: predefinições de 60, 90, 120 e 240 minutos.
• Veja o clima, o nascer e o pôr do sol do local na tela do timer.

Planeje seu set, parte por parte.
• Divida o anel em intro, subida, clímax e final, e arraste para ajustar.
• Comece com um formato aberto de 4 trechos e aplique uma sugestão por gênero quando quiser.

FX, sem multiefeitos.
• 18 efeitos em cinco abas: DELAY, REVERB, MOD, FILTER e GLITCH.
• DELAY: Delay com os modos Tape, BBD, Hi-Fi, Clean e Ghost, além de Echo, Dub Echo, Shift Echo, Multi Tap e Digi Echo.
• REVERB: Reverb com nove ambientes, de Room e Plate a Shimmer e Spring, além de Space para ambiências longas que seguem a batida.
• MOD: Chorus, Flanger e Phaser. FILTER: Filter, Drive, Crush e Comp. GLITCH: Roll, Grain e FX-ONE.
• Use como a seção de efeitos de um mixer: efeito, batida, nível, TAP e ON/OFF.
• Escolha de 1/4 a 4 batidas e use o X-PAD para aplicar um efeito só enquanto segura.
• Ajuste valores como feedback e mix, e adicione um segundo efeito em série.
• Cada efeito tem um cartão que explica o som e quando usar, e um guia passo a passo mostra tudo na primeira vez.

Gravação, sem gravador.
• Grave a saída master do mixer, com os FX, em arquivo WAV de 48 kHz/24 bits.
• Acompanhe a gravação com uma forma de onda ao vivo dos últimos 30 segundos, uma visão geral do set inteiro e um medidor de nível de entrada.
• Adicione marcadores durante a gravação e bloqueie a tela.

Grande o bastante para ler na cabine.
• No iPad e no iPhone Duo aberto, o maki muda para layouts maiores com a programação.
• Fechado, o iPhone Duo continua mostrando o timer na tela externa.
• A tela fica ligada enquanto o maki estiver ativo.

Os horários seguem a programação.
• Organize os DJs e horários do line-up em uma só linha do tempo.
• Entre no modo ao vivo e todo o line-up se reajusta ao momento do seu toque.
• O próximo DJ e o horário da troca ficam sempre visíveis, e você pode começar automaticamente no horário previsto.
• A programação está disponível no iPad e no iPhone Duo aberto.

Conexão do mixer
• O maki reconhece o mixer assim que você conecta por USB.
• Na primeira vez, um guia ilustrado passo a passo mostra a configuração; depois, você confere tudo em uma tela.
• O mixer conectado e o caminho do sinal aparecem no topo de todas as telas.

Mixers compatíveis
FX e gravação funcionam com um Allen & Heath Xone:96 conectado por USB. O suporte a outros mixers está previsto.
O maki é grátis para baixar. O maki Pro é uma compra única.

Site: {site}
Contato: admin@trailmagic.co.kr""")

L["id"] = dict(asc="인도네시아어", path="/id/",
subtitle="Navigator set live Anda",
promo="Tak perlu bawa timer, perekam, atau unit efek. Sisa waktu, alur set, FX, dan rekaman master dalam satu aplikasi di ponsel Anda. maki, navigator set live Anda.",
keywords="set,jadwal,line-up,hitung mundur,efek,mixer,rekam,booth,alur,bpm,echo,reverb",
whats_new="""FX baru ala mixer
• 18 efek di lima tab: DELAY, REVERB, MOD, FILTER, dan GLITCH.
• Efek baru: Shift Echo, Multi Tap, Space, dan Chorus.
• Delay dengan lima karakter (Tape, BBD, Hi-Fi, Clean, dan Ghost); reverb dan echo terdengar lebih penuh dan halus.
• Pilih efek dan ketukan, lalu mainkan dengan LEVEL/DEPTH, TAP, dan pad ON besar.
• Pad ketukan yang ditahan untuk fill cepat, plus efek kedua secara seri jika perlu.
• Kartu efek menjelaskan tiap suara, dan tur singkat memandu Anda saat pertama kali.

Pengaturan mixer lebih mudah
• Panduan bergambar untuk menyambungkan Xone:96, dan pemeriksaan cepat setiap kali tersambung.
• Pemeriksaan singkat sebelum setiap rekaman, dengan petunjuk saat sinyal master tidak masuk.
• Perbaikan MUTE ALL dan koneksi.

Jadwal
• Mulai jadwal tersimpan dari sekarang, atau tetap pakai waktu yang dijadwalkan.
• Tata letak lebih besar dengan jadwal di perangkat yang dibuka.""",
description="""Tinggalkan timer, perekam, dan unit efek di rumah. maki menampilkan sisa waktu, alur set, dan jadwal di satu layar, dan saat mixer tersambung lewat USB, maki juga menangani FX dan rekaman master, semuanya dari ponsel Anda. Navigator set live Anda untuk iPhone, iPad, dan iPhone Duo.

Sisa waktu, sekilas pandang.
• Lihat sisa waktu set dan bagian yang sedang berjalan pada cincin besar dengan hitung mundur.
• Atur durasi set dengan sekali ketuk: preset 60, 90, 120, dan 240 menit.
• Lihat cuaca serta waktu matahari terbit dan terbenam di lokasi Anda pada layar timer.

Rancang set Anda, bagian demi bagian.
• Bagi cincin menjadi intro, build-up, puncak, dan penutup, lalu seret untuk menyesuaikan.
• Mulai dari format terbuka 4 bagian, dan terapkan saran per genre kapan pun Anda mau.

FX, tanpa unit efek.
• 18 efek di lima tab: DELAY, REVERB, MOD, FILTER, dan GLITCH.
• DELAY: Delay dengan mode Tape, BBD, Hi-Fi, Clean, dan Ghost, plus Echo, Dub Echo, Shift Echo, Multi Tap, dan Digi Echo.
• REVERB: Reverb dengan sembilan ruang, dari Room dan Plate hingga Shimmer dan Spring, plus Space untuk ambience panjang yang mengikuti ketukan.
• MOD: Chorus, Flanger, dan Phaser. FILTER: Filter, Drive, Crush, dan Comp. GLITCH: Roll, Grain, dan FX-ONE.
• Mainkan seperti bagian efek pada mixer: efek, ketukan, level, TAP, dan ON/OFF.
• Pilih dari 1/4 hingga 4 ketukan, dan gunakan X-PAD agar efek hanya aktif selama ditahan.
• Atur nilai seperti feedback dan mix, lalu tambahkan efek kedua secara seri.
• Setiap efek punya kartu yang menjelaskan suaranya dan kapan dipakai, dan panduan langkah demi langkah menemani Anda saat pertama kali.

Rekaman, tanpa perekam.
• Rekam output master mixer, lengkap dengan FX, sebagai file WAV 48 kHz/24-bit.
• Pantau rekaman dengan gelombang live 30 detik terakhir, ringkasan seluruh set, dan meter level input.
• Tambahkan penanda saat merekam dan kunci layar.

Cukup besar untuk dibaca di booth.
• Di iPad dan iPhone Duo yang dibuka, maki beralih ke tata letak lebih besar dengan jadwal.
• Saat dilipat, iPhone Duo tetap menampilkan timer di layar luarnya.
• Layar tetap menyala selama maki aktif.

Waktu set mengikuti jadwal.
• Kelola semua DJ dan slot waktu line-up dalam satu linimasa.
• Mulai mode live dan seluruh line-up diatur ulang sejak saat Anda mengetuk.
• DJ berikutnya dan waktu pergantian selalu tampil, dan Anda bisa memilih mulai otomatis pada waktu yang dijadwalkan.
• Jadwal tersedia di iPad dan iPhone Duo yang dibuka.

Koneksi mixer
• maki mengenali mixer Anda begitu disambungkan lewat USB.
• Saat pertama kali, panduan bergambar langkah demi langkah memandu pengaturan; setelah itu, periksa semuanya di satu layar.
• Mixer yang tersambung dan jalur sinyal tampil di bagian atas setiap layar.

Mixer yang didukung
FX dan rekaman berfungsi dengan Allen & Heath Xone:96 yang tersambung lewat USB. Dukungan untuk mixer lain sedang direncanakan.
maki gratis diunduh. maki Pro adalah pembelian sekali.

Situs web: {site}
Kontak: admin@trailmagic.co.kr""")

# Malay: a store and website language only (the app UI has no Malay yet).
# Follows the newer en-US copy (2026-12-02 evening) whose section heads are the promo film lines.
L["ms"] = dict(asc="말레이어", path="/ms/",
subtitle="Navigator set langsung anda",
promo="Tak perlu bawa pemasa, perakam atau unit kesan. Baki masa, aliran set, FX dan rakaman master dalam satu aplikasi di telefon anda. maki, navigator set langsung anda.",
keywords="set,kira detik,bpm,latihan,persembahan,senarai lagu,mixing,kesan,rakaman,booth,kelab,echo,reverb",
whats_new="""FX baharu gaya mikser
• 18 kesan dalam lima tab: DELAY, REVERB, MOD, FILTER dan GLITCH.
• Kesan baharu: Shift Echo, Multi Tap, Space dan Chorus.
• Delay dengan lima karakter (Tape, BBD, Hi-Fi, Clean dan Ghost); reverb dan echo kedengaran lebih penuh dan lembut.
• Pilih kesan dan rentak, kemudian mainkan dengan LEVEL/DEPTH, TAP dan pad ON yang besar.
• Pad rentak yang ditekan dan ditahan untuk fill pantas, serta kesan kedua secara bersiri jika perlu.
• Kad kesan menerangkan setiap bunyi, dan lawatan ringkas membimbing anda pada kali pertama.

Tetapan mikser lebih mudah
• Panduan bergambar untuk menyambungkan Xone:96, dan semakan pantas setiap kali disambungkan.
• Semakan ringkas sebelum setiap rakaman, dengan petunjuk apabila isyarat master tidak masuk.
• Penambahbaikan MUTE ALL dan sambungan.

Jadual
• Mulakan jadual yang disimpan dari sekarang, atau kekalkan masa yang dijadualkan.
• Susun atur lebih besar dengan jadual pada peranti yang dibuka lipatannya.""",
description="""Tinggalkan pemasa, perakam dan unit kesan di rumah. maki memaparkan baki masa, aliran set dan jadual dalam satu skrin, dan apabila anda menyambungkan mikser melalui USB, maki turut mengendalikan FX dan rakaman master, semuanya dari telefon anda. Navigator set langsung anda untuk iPhone, iPad dan iPhone Duo.

Baki masa, sekali pandang.
• Lihat baki masa set dan peringkat semasa pada gelang besar dengan kiraan detik.
• Tetapkan tempoh set dengan satu ketikan: pratetap 60, 90, 120 dan 240 minit.
• Lihat cuaca tempatan serta waktu matahari terbit dan terbenam pada skrin pemasa.

Rancang set anda, segmen demi segmen.
• Bahagikan gelang kepada peringkat intro, membina, puncak dan penutup, kemudian seret untuk melaras.
• Bermula dengan format terbuka 4 peringkat, dan gunakan cadangan mengikut genre bila-bila masa anda mahu.

FX, tanpa unit kesan.
• 18 kesan dalam lima tab: DELAY, REVERB, MOD, FILTER dan GLITCH.
• DELAY: Delay dengan mod Tape, BBD, Hi-Fi, Clean dan Ghost, serta Echo, Dub Echo, Shift Echo, Multi Tap dan Digi Echo.
• REVERB: Reverb dengan sembilan ruang, dari Room dan Plate hingga Shimmer dan Spring, serta Space untuk suasana panjang yang mengikut rentak.
• MOD: Chorus, Flanger dan Phaser. FILTER: Filter, Drive, Crush dan Comp. GLITCH: Roll, Grain dan FX-ONE.
• Mainkan seperti bahagian kesan pada mikser: pilih kesan, rentak, tahap, TAP dan ON/OFF.
• Pilih dari 1/4 hingga 4 rentak, dan gunakan X-PAD supaya kesan hanya aktif selagi anda menekannya.
• Laraskan nilai seperti feedback dan mix, dan tambah kesan kedua secara bersiri.
• Setiap kesan mempunyai kad yang menerangkan bunyinya dan bila hendak menggunakannya, dan panduan langkah demi langkah membantu anda pada kali pertama.

Rakaman, tanpa perakam.
• Rakam output master mikser, lengkap dengan FX, sebagai fail WAV 48 kHz/24-bit.
• Pantau rakaman dengan bentuk gelombang langsung 30 saat, gambaran keseluruhan set dan meter tahap input.
• Tambah penanda semasa merakam dan kunci skrin.

Cukup besar untuk dibaca di booth.
• Pada iPad dan iPhone Duo yang dibuka lipatannya, maki beralih kepada susun atur lebih besar bersama jadual.
• Apabila dilipat, iPhone Duo masih memaparkan pemasa pada skrin penutupnya.
• Skrin kekal menyala semasa maki aktif.

Masa set mengikut jadual.
• Urus DJ dan slot masa barisan dalam satu garis masa.
• Ketik Start live untuk menyusun semula masa seluruh barisan bermula dari saat anda mengetik.
• DJ seterusnya dan masa pertukaran sentiasa dipaparkan, dan anda boleh memilih untuk bermula secara automatik pada masa yang dijadualkan.
• Jadual tersedia pada iPad dan iPhone Duo yang dibuka lipatannya.

Sambungan mikser
• maki mengenal pasti mikser anda sebaik sahaja disambungkan melalui USB.
• Pada kali pertama, panduan bergambar langkah demi langkah membimbing tetapan; selepas itu, semak semuanya dalam satu skrin.
• Lihat mikser yang disambungkan dan laluan isyarat di bahagian atas setiap skrin.

Mikser yang disokong
FX dan rakaman berfungsi dengan Allen & Heath Xone:96 yang disambungkan melalui USB. Sokongan untuk lebih banyak mikser sedang dirancang.
maki percuma untuk dimuat turun. maki Pro ialah pembelian sekali.

Laman web: {site}
Hubungi: admin@trailmagic.co.kr""")

L["vi"] = dict(asc="베트남어", path="/vi/",
subtitle="Dẫn đường cho set live của bạn",
promo="Không cần mang hẹn giờ, máy ghi âm hay bộ hiệu ứng. Thời gian còn lại, dòng chảy set, FX và ghi âm master trong một ứng dụng trên điện thoại. maki dẫn đường cho set live.",
keywords="set,lịch diễn,lineup,đếm ngược,hiệu ứng,mixer,ghi âm,booth,dòng chảy,bpm,echo",
whats_new="""FX mới theo kiểu mixer
• 18 hiệu ứng trên năm tab: DELAY, REVERB, MOD, FILTER và GLITCH.
• Hiệu ứng mới: Shift Echo, Multi Tap, Space và Chorus.
• Delay có năm chất âm (Tape, BBD, Hi-Fi, Clean và Ghost); reverb và echo dày và mượt hơn.
• Chọn hiệu ứng, chọn nhịp rồi chơi bằng LEVEL/DEPTH, TAP và pad ON lớn.
• Pad nhịp giữ để fill nhanh, kèm tùy chọn hiệu ứng thứ hai nối tiếp.
• Thẻ hiệu ứng giải thích từng âm thanh, và hướng dẫn ngắn đưa bạn đi một vòng ở lần đầu.

Kết nối mixer dễ hơn
• Hướng dẫn bằng hình để kết nối Xone:96, và kiểm tra nhanh mỗi lần kết nối.
• Kiểm tra ngắn trước mỗi lần ghi, kèm gợi ý khi không có tín hiệu master.
• Sửa lỗi MUTE ALL và kết nối.

Lịch diễn
• Bắt đầu lịch diễn đã lưu ngay từ bây giờ, hoặc giữ giờ đã lên lịch.
• Bố cục lớn hơn với lịch diễn trên thiết bị khi mở ra.""",
description="""Để đồng hồ hẹn giờ, máy ghi âm và bộ hiệu ứng ở nhà. maki hiển thị thời gian còn lại, dòng chảy set và lịch diễn trên một màn hình, và khi bạn kết nối mixer qua USB, maki lo luôn FX và ghi âm master, tất cả từ điện thoại của bạn. Người dẫn đường cho set live của bạn trên iPhone, iPad và iPhone Duo.

Thời gian còn lại, nhìn là thấy.
• Xem thời gian còn lại của set và của đoạn hiện tại trên vòng tròn lớn với đồng hồ đếm ngược.
• Đặt thời lượng set chỉ với một chạm: 60, 90, 120 và 240 phút.
• Xem thời tiết, giờ bình minh và hoàng hôn tại nơi bạn ở ngay trên màn hình hẹn giờ.

Lên kế hoạch cho set, từng đoạn một.
• Chia vòng tròn thành mở đầu, tăng dần, cao trào và kết thúc, rồi kéo để điều chỉnh.
• Bắt đầu với định dạng mở 4 đoạn và áp dụng gợi ý theo thể loại khi bạn muốn.

FX, không cần bộ hiệu ứng.
• 18 hiệu ứng trên năm tab: DELAY, REVERB, MOD, FILTER và GLITCH.
• DELAY: Delay với các chế độ Tape, BBD, Hi-Fi, Clean và Ghost, cùng Echo, Dub Echo, Shift Echo, Multi Tap và Digi Echo.
• REVERB: Reverb với chín không gian, từ Room và Plate đến Shimmer và Spring, cùng Space cho không gian dài bám theo nhịp.
• MOD: Chorus, Flanger và Phaser. FILTER: Filter, Drive, Crush và Comp. GLITCH: Roll, Grain và FX-ONE.
• Điều khiển giống bộ hiệu ứng trên mixer: hiệu ứng, nhịp, mức, TAP và ON/OFF.
• Chọn từ 1/4 đến 4 nhịp, và dùng X-PAD để hiệu ứng chỉ chạy khi bạn giữ.
• Tinh chỉnh các giá trị như feedback và mix, và thêm hiệu ứng thứ hai nối tiếp.
• Mỗi hiệu ứng có một thẻ giải thích âm thanh và lúc nên dùng, và lần đầu có hướng dẫn từng bước.

Ghi âm, không cần máy ghi âm.
• Ghi đầu ra master của mixer, kèm cả FX, thành tệp WAV 48 kHz/24-bit.
• Theo dõi bản ghi với dạng sóng trực tiếp 30 giây gần nhất, toàn cảnh cả set và đồng hồ mức đầu vào.
• Thêm điểm đánh dấu khi đang ghi và khóa màn hình.

Đủ lớn để đọc rõ trong booth.
• Trên iPad và iPhone Duo khi mở ra, maki chuyển sang bố cục lớn hơn kèm lịch diễn.
• Khi gập lại, iPhone Duo vẫn hiển thị hẹn giờ trên màn hình ngoài.
• Màn hình luôn sáng khi maki đang hoạt động.

Giờ diễn tự chạy theo lịch diễn.
• Quản lý các DJ và khung giờ của lineup trên một dòng thời gian.
• Bắt đầu chế độ trực tiếp, cả lineup được sắp lại theo đúng lúc bạn chạm.
• Luôn hiện DJ tiếp theo và giờ đổi lượt, và bạn có thể chọn tự động bắt đầu vào giờ đã lên lịch.
• Lịch diễn có trên iPad và iPhone Duo khi mở ra.

Kết nối mixer
• maki nhận ra mixer ngay khi bạn cắm qua USB.
• Lần đầu, hướng dẫn từng bước bằng hình giúp bạn thiết lập; sau đó, kiểm tra mọi thứ trên một màn hình.
• Mixer đang kết nối và đường tín hiệu luôn hiện ở đầu mọi màn hình.

Mixer được hỗ trợ
FX và ghi âm hoạt động với Allen & Heath Xone:96 kết nối qua USB. Sẽ hỗ trợ thêm các mixer khác.
maki tải về miễn phí. maki Pro là gói mua một lần.

Trang web: {site}
Liên hệ: admin@trailmagic.co.kr""")

L["th"] = dict(asc="태국어", path="/th/",
subtitle="ตัวนำทางเซ็ตไลฟ์ของคุณ",
promo="ไม่ต้องพกตัวจับเวลา เครื่องบันทึก หรือเครื่องเอฟเฟกต์ เวลาที่เหลือ โฟลว์ของเซ็ต FX และการบันทึกมาสเตอร์ ครบในแอปเดียวบนมือถือ maki ตัวนำทางเซ็ตไลฟ์ของคุณ",
keywords="เซ็ต,ตารางเวลา,ไลน์อัพ,นับถอยหลัง,เอฟเฟกต์,มิกเซอร์,บันทึกเสียง,ดีเจ,โฟลว์,bpm",
whats_new="""FX ใหม่แบบมิกเซอร์
• 18 เอฟเฟกต์ใน 5 แท็บ: DELAY, REVERB, MOD, FILTER และ GLITCH
• เอฟเฟกต์ใหม่: Shift Echo, Multi Tap, Space และ Chorus
• Delay มี 5 คาแรกเตอร์ (Tape, BBD, Hi-Fi, Clean และ Ghost) ส่วนรีเวิร์บและเอคโค่ฟังแน่นและนุ่มขึ้น
• เลือกเอฟเฟกต์ เลือกจังหวะ แล้วเล่นด้วย LEVEL/DEPTH, TAP และแพด ON ขนาดใหญ่
• แพดจังหวะแบบกดค้างสำหรับฟิลล์เร็ว ๆ และเพิ่มเอฟเฟกต์ที่สองแบบต่ออนุกรมได้
• การ์ดเอฟเฟกต์อธิบายเสียงแต่ละแบบ และทัวร์สั้น ๆ พาดูทุกอย่างในครั้งแรก

ตั้งค่ามิกเซอร์ง่ายขึ้น
• คู่มือภาพสำหรับเชื่อมต่อ Xone:96 และตรวจสอบอย่างรวดเร็วทุกครั้งที่เชื่อมต่อ
• ตรวจสอบสั้น ๆ ก่อนบันทึกทุกครั้ง พร้อมคำแนะนำเมื่อไม่มีสัญญาณมาสเตอร์เข้า
• แก้ไข MUTE ALL และการเชื่อมต่อ

ตารางเวลา
• เริ่มตารางเวลาที่บันทึกไว้ตั้งแต่ตอนนี้ หรือใช้เวลาตามกำหนดเดิม
• เลย์เอาต์ใหญ่ขึ้นพร้อมตารางเวลาบนอุปกรณ์ที่กางออก""",
description="""ทิ้งตัวจับเวลา เครื่องบันทึก และเครื่องเอฟเฟกต์ไว้ที่บ้านได้เลย maki แสดงเวลาที่เหลือ โฟลว์ของเซ็ต และตารางเวลาในหน้าจอเดียว และเมื่อเชื่อมต่อมิกเซอร์ผ่าน USB ก็จัดการ FX และการบันทึกมาสเตอร์ได้ด้วย ทั้งหมดจากมือถือของคุณ ตัวนำทางเซ็ตไลฟ์ของคุณบน iPhone, iPad และ iPhone Duo

เวลาที่เหลือเห็นได้ในทันที
• ดูเวลาที่เหลือของเซ็ตและของช่วงปัจจุบันบนวงแหวนขนาดใหญ่พร้อมนับถอยหลัง
• ตั้งความยาวเซ็ตได้ในแตะเดียวด้วยค่าที่ตั้งไว้ 60, 90, 120 และ 240 นาที
• ดูสภาพอากาศ เวลาพระอาทิตย์ขึ้นและตกของตำแหน่งปัจจุบันบนหน้าจอตัวจับเวลา

วางแผนเซ็ตทีละช่วง
• แบ่งวงแหวนเป็นช่วงอินโทร บิลด์อัพ พีค และช่วงจบ แล้วลากเพื่อปรับ
• เริ่มจากรูปแบบเปิด 4 ช่วง และใช้คำแนะนำตามแนวเพลงเมื่อต้องการ

ไม่ต้องใช้เครื่องเอฟเฟกต์ มือถือเครื่องเดียวก็ใส่ FX ได้
• 18 เอฟเฟกต์ใน 5 แท็บ: DELAY, REVERB, MOD, FILTER และ GLITCH
• DELAY: Delay พร้อมโหมด Tape, BBD, Hi-Fi, Clean และ Ghost รวมถึง Echo, Dub Echo, Shift Echo, Multi Tap และ Digi Echo
• REVERB: Reverb 9 พื้นที่ ตั้งแต่ Room และ Plate ไปจนถึง Shimmer และ Spring พร้อม Space สำหรับบรรยากาศยาวที่ตามจังหวะ
• MOD: Chorus, Flanger และ Phaser / FILTER: Filter, Drive, Crush และ Comp / GLITCH: Roll, Grain และ FX-ONE
• ควบคุมแบบเดียวกับส่วนเอฟเฟกต์ของมิกเซอร์: เอฟเฟกต์ จังหวะ ระดับ TAP และ ON/OFF
• เลือกได้ตั้งแต่ 1/4 ถึง 4 จังหวะ และใช้ X-PAD เพื่อให้เอฟเฟกต์ทำงานเฉพาะตอนกดค้าง
• ปรับค่าอย่าง feedback และ mix อย่างละเอียด และเพิ่มเอฟเฟกต์ที่สองแบบต่ออนุกรม
• ทุกเอฟเฟกต์มีการ์ดอธิบายเสียงและช่วงที่ควรใช้ และมีคู่มือทีละขั้นในครั้งแรก

ไม่ต้องใช้เครื่องบันทึก มือถือเครื่องเดียวก็อัดเสียงได้
• บันทึกเอาต์พุตมาสเตอร์ของมิกเซอร์รวม FX เป็นไฟล์ WAV 48 kHz/24-bit
• ติดตามการบันทึกด้วยเวฟฟอร์มสด 30 วินาทีล่าสุด ภาพรวมทั้งเซ็ต และมิเตอร์ระดับอินพุต
• เพิ่มมาร์กเกอร์ระหว่างบันทึกและล็อกหน้าจอได้

ใหญ่พอให้อ่านง่ายในบูธ
• บน iPad และ iPhone Duo ที่กางออก maki จะเปลี่ยนเป็นเลย์เอาต์ที่ใหญ่ขึ้นพร้อมตารางเวลา
• เมื่อพับ iPhone Duo ยังคงแสดงตัวจับเวลาบนหน้าจอด้านนอก
• หน้าจอจะเปิดค้างไว้ขณะที่ maki ทำงาน

เวลาเล่นเปลี่ยนตามตารางเวลาอัตโนมัติ
• จัดการดีเจและช่วงเวลาทั้งหมดของไลน์อัพบนไทม์ไลน์เดียว
• เริ่มโหมดไลฟ์ แล้วไลน์อัพทั้งหมดจะจัดเวลาใหม่ตามเวลาที่คุณแตะ
• แสดงดีเจคนถัดไปและเวลาเปลี่ยนตัวตลอด และเลือกให้เริ่มอัตโนมัติตามเวลาที่กำหนดได้
• ตารางเวลาใช้ได้บน iPad และ iPhone Duo ที่กางออก

การเชื่อมต่อมิกเซอร์
• maki รู้จักมิกเซอร์ทันทีที่เชื่อมต่อผ่าน USB
• ครั้งแรกมีคู่มือภาพทีละขั้นพาตั้งค่า หลังจากนั้นตรวจสอบทุกอย่างได้ในหน้าจอเดียว
• มิกเซอร์ที่เชื่อมต่อและเส้นทางสัญญาณแสดงอยู่ด้านบนของทุกหน้าจอ

มิกเซอร์ที่รองรับ
FX และการบันทึกใช้ได้กับ Allen & Heath Xone:96 ที่เชื่อมต่อผ่าน USB และมีแผนรองรับมิกเซอร์รุ่นอื่นเพิ่ม
ดาวน์โหลด maki ได้ฟรี และ maki Pro เป็นการซื้อครั้งเดียว

เว็บไซต์: {site}
ติดต่อ: admin@trailmagic.co.kr""")

L["hi"] = dict(asc="힌디어", path="/hi/",
subtitle="आपके लाइव सेट का नेविगेटर",
promo="टाइमर, रिकॉर्डर और FX यूनिट साथ ले जाने की ज़रूरत नहीं। बचा हुआ समय, सेट फ़्लो, FX और मास्टर रिकॉर्डिंग, आपके फ़ोन पर एक ही ऐप में। maki, आपके लाइव सेट का नेविगेटर।",
keywords="सेट,समय-सारणी,लाइनअप,काउंटडाउन,इफ़ेक्ट,मिक्सर,रिकॉर्डिंग,फ़्लो,डीजे,bpm",
whats_new="""मिक्सर जैसे नए FX
• पाँच टैब में 18 इफ़ेक्ट: DELAY, REVERB, MOD, FILTER और GLITCH।
• नए इफ़ेक्ट: Shift Echo, Multi Tap, Space और Chorus।
• Delay में पाँच रंग (Tape, BBD, Hi-Fi, Clean और Ghost); रिवर्ब और इको अब ज़्यादा भरे और मुलायम।
• इफ़ेक्ट और बीट चुनें, फिर LEVEL/DEPTH, TAP और बड़े ON पैड से बजाएँ।
• तेज़ फ़िल के लिए दबाए रखने वाले बीट पैड, और चाहें तो दूसरा इफ़ेक्ट सीरीज़ में।
• इफ़ेक्ट कार्ड हर साउंड समझाते हैं, और पहली बार एक छोटा टूर सब दिखाता है।

मिक्सर सेटअप अब आसान
• Xone:96 जोड़ने के लिए चित्रों वाली गाइड, और हर बार जोड़ने पर तुरंत जाँच।
• हर रिकॉर्डिंग से पहले छोटी जाँच, और मास्टर सिग्नल न आने पर संकेत।
• MUTE ALL और कनेक्शन से जुड़े सुधार।

समय-सारणी
• सेव की गई समय-सारणी अभी से शुरू करें, या तय समय ही रखें।
• खुले डिवाइस पर समय-सारणी के साथ बड़ा लेआउट।""",
description="""टाइमर, रिकॉर्डर और FX यूनिट घर पर छोड़ दें। maki बचा हुआ समय, सेट फ़्लो और समय-सारणी एक ही स्क्रीन पर दिखाता है, और USB से मिक्सर जोड़ने पर FX और मास्टर रिकॉर्डिंग भी संभालता है, सब आपके फ़ोन से। iPhone, iPad और iPhone Duo के लिए आपके लाइव सेट का नेविगेटर।

बचा हुआ समय, एक नज़र में
• सेट और मौजूदा खंड का बचा समय बड़े रिंग और काउंटडाउन पर देखें।
• 60, 90, 120 और 240 मिनट के प्रीसेट से एक टैप में सेट की अवधि तय करें।
• टाइमर स्क्रीन पर अपनी जगह का मौसम, सूर्योदय और सूर्यास्त देखें।

अपना सेट प्लान करें, हिस्सा-दर-हिस्सा
• रिंग को इंट्रो, बिल्ड-अप, चरम और आउट्रो में बाँटें, और खींचकर बदलें।
• 4 खंडों वाले खुले फ़ॉर्मैट से शुरू करें, और जब चाहें शैली के हिसाब से सुझाव लगाएँ।

FX, बिना FX यूनिट के
• पाँच टैब में 18 इफ़ेक्ट: DELAY, REVERB, MOD, FILTER और GLITCH।
• DELAY: Tape, BBD, Hi-Fi, Clean और Ghost मोड वाला Delay, साथ में Echo, Dub Echo, Shift Echo, Multi Tap और Digi Echo।
• REVERB: Room और Plate से लेकर Shimmer और Spring तक नौ स्पेस वाला Reverb, साथ में बीट के साथ चलने वाले लंबे माहौल के लिए Space।
• MOD: Chorus, Flanger और Phaser। FILTER: Filter, Drive, Crush और Comp। GLITCH: Roll, Grain और FX-ONE।
• मिक्सर की इफ़ेक्ट यूनिट की तरह चलाएँ: इफ़ेक्ट, बीट, लेवल, TAP और ON/OFF।
• 1/4 से 4 बीट तक चुनें, और X-PAD से इफ़ेक्ट सिर्फ़ तब तक लगाएँ जब तक दबाए रखें।
• फ़ीडबैक और मिक्स जैसी वैल्यू बारीकी से बदलें, और दूसरा इफ़ेक्ट सीरीज़ में जोड़ें।
• हर इफ़ेक्ट का एक कार्ड बताता है कि वह कैसा सुनाई देता है और कब काम आता है, और पहली बार एक-एक कदम की गाइड साथ चलती है।

रिकॉर्डिंग, बिना रिकॉर्डर के
• मिक्सर का मास्टर आउटपुट, FX समेत, 48 kHz/24-bit WAV फ़ाइल में रिकॉर्ड करें।
• पिछले 30 सेकंड का लाइव वेवफ़ॉर्म, पूरे सेट का ओवरव्यू और इनपुट लेवल मीटर देखते हुए रिकॉर्ड करें।
• रिकॉर्डिंग के दौरान मार्कर जोड़ें और स्क्रीन लॉक करें।

बूथ में भी पढ़ने लायक बड़ी स्क्रीन
• iPad और खुले iPhone Duo पर maki समय-सारणी के साथ बड़े लेआउट में बदल जाता है।
• मोड़ने पर भी iPhone Duo अपनी बाहरी स्क्रीन पर टाइमर दिखाता रहता है।
• maki चालू रहने तक स्क्रीन जली रहती है।

सेट का समय, समय-सारणी के हिसाब से
• लाइनअप के सभी DJ और टाइम स्लॉट एक ही टाइमलाइन पर संभालें।
• लाइव मोड शुरू करें, और पूरा लाइनअप आपके टैप के समय से दोबारा सेट हो जाता है।
• अगला DJ और बदलाव का समय हमेशा दिखता है, और आप तय समय पर अपने-आप शुरू होना चुन सकते हैं।
• समय-सारणी iPad और खुले iPhone Duo पर मिलती है।

मिक्सर कनेक्शन
• USB से जोड़ते ही maki आपके मिक्सर को पहचान लेता है।
• पहली बार चित्रों वाली एक-एक कदम की गाइड सेटअप कराती है; उसके बाद सब कुछ एक स्क्रीन पर जाँचें।
• जुड़ा मिक्सर और सिग्नल पाथ हर स्क्रीन के ऊपर दिखता है।

समर्थित मिक्सर
FX और रिकॉर्डिंग USB से जुड़े Allen & Heath Xone:96 के साथ काम करते हैं। और मिक्सर जोड़ने की योजना है।
maki मुफ़्त में डाउनलोड करें। maki Pro एक बार की ख़रीद है।

वेबसाइट: {site}
संपर्क: admin@trailmagic.co.kr""")

L["ar-SA"] = dict(asc="아랍어", path="/ar/",
subtitle="مرشدك في السِت المباشر",
promo="لا حاجة لحمل مؤقت أو مسجّل أو وحدة مؤثرات. الوقت المتبقي وتدفق السِت وFX وتسجيل الماستر في تطبيق واحد على هاتفك. maki، مرشدك في السِت المباشر.",
keywords="سيت,جدول,تشكيلة,عد تنازلي,مؤثرات,مكسر,تسجيل,دي جي,تدفق,bpm",
whats_new="""مؤثرات FX جديدة بأسلوب المكسر
• 18 مؤثرًا في خمسة تبويبات: DELAY وREVERB وMOD وFILTER وGLITCH.
• مؤثرات جديدة: Shift Echo وMulti Tap وSpace وChorus.
• يأتي Delay بخمسة طابعات صوتية (Tape وBBD وHi-Fi وClean وGhost)، وأصبح الريفيرب والصدى أغنى وأنعم.
• اختر المؤثر والإيقاع، ثم اعزف باستخدام LEVEL/DEPTH وTAP ولوحة ON الكبيرة.
• لوحات إيقاع تعمل أثناء الضغط للحشوات السريعة، مع مؤثر ثانٍ متسلسل اختياري.
• بطاقات تشرح صوت كل مؤثر، وجولة قصيرة تعرّفك على كل شيء في المرة الأولى.

إعداد أسهل للمكسر
• دليل مصوّر لتوصيل Xone:96، وفحص سريع عند كل اتصال.
• فحص قصير قبل كل تسجيل، مع تلميح عندما لا تصل إشارة الماستر.
• إصلاحات لـ MUTE ALL والاتصال.

الجدول الزمني
• ابدأ جدولًا محفوظًا من الآن، أو احتفظ بالأوقات المحددة.
• تخطيط أكبر مع الجدول الزمني على الأجهزة المفتوحة.""",
description="""اترك المؤقت والمسجّل ووحدة المؤثرات في المنزل. يعرض maki الوقت المتبقي وتدفق السِت والجدول الزمني على شاشة واحدة، وعند توصيل المكسر عبر USB يتولى أيضًا المؤثرات وتسجيل الماستر، وكل ذلك من هاتفك. مرشدك في السِت المباشر على iPhone وiPad وiPhone Duo.

الوقت المتبقي بنظرة واحدة.
• شاهد الوقت المتبقي من السِت ومن المرحلة الحالية على حلقة كبيرة مع عدّ تنازلي.
• اضبط طول السِت بلمسة واحدة: 60 و90 و120 و240 دقيقة.
• شاهد الطقس ووقتَي الشروق والغروب لموقعك على شاشة المؤقت.

خطّط السِت قسمًا بقسم.
• قسّم الحلقة إلى مقدمة وتصاعد وذروة وختام، واسحب لتعديلها.
• ابدأ بتنسيق مفتوح من 4 مراحل، وطبّق اقتراحًا حسب النوع الموسيقي متى شئت.

مؤثرات FX بلا وحدة مؤثرات.
• 18 مؤثرًا في خمسة تبويبات: DELAY وREVERB وMOD وFILTER وGLITCH.
• DELAY: مؤثر Delay بأوضاع Tape وBBD وHi-Fi وClean وGhost، إضافة إلى Echo وDub Echo وShift Echo وMulti Tap وDigi Echo.
• REVERB: مؤثر Reverb بتسع مساحات من Room وPlate إلى Shimmer وSpring، إضافة إلى Space لأجواء طويلة تتبع الإيقاع.
• MOD: Chorus وFlanger وPhaser. FILTER: Filter وDrive وCrush وComp. GLITCH: Roll وGrain وFX-ONE.
• تحكّم بها كما في قسم المؤثرات في المكسر: المؤثر، الإيقاع، المستوى، TAP ثم ON/OFF.
• اختر من 1/4 إيقاع إلى 4 إيقاعات، واستخدم X-PAD ليعمل المؤثر فقط أثناء الضغط.
• اضبط قيمًا مثل feedback وmix بدقة، وأضف مؤثرًا ثانيًا متسلسلًا.
• لكل مؤثر بطاقة تشرح صوته ومتى تستخدمه، ودليل خطوة بخطوة يرافقك في المرة الأولى.

التسجيل بلا جهاز تسجيل.
• سجّل مخرج الماستر من المكسر مع المؤثرات في ملف WAV بدقة 48 كيلوهرتز/24 بت.
• تابع التسجيل عبر موجة حية لآخر 30 ثانية، ونظرة عامة على السِت كاملًا، ومقياس لمستوى الدخل.
• أضف علامات أثناء التسجيل واقفل الشاشة.

كبيرة بما يكفي لقراءتها في البوث.
• على iPad وiPhone Duo المفتوح، ينتقل maki إلى تخطيطات أكبر مع الجدول الزمني.
• عند طيّه، يواصل iPhone Duo عرض المؤقت على شاشته الخارجية.
• تبقى الشاشة مضاءة ما دام maki نشطًا.

أوقات السِت تتبع الجدول الزمني.
• أدِر جميع الدي جي والفترات الزمنية في التشكيلة على خط زمني واحد.
• ابدأ الوضع المباشر ليُعاد توقيت التشكيلة كلها من لحظة لمستك.
• يظهر الدي جي التالي ووقت التبديل دائمًا، ويمكنك اختيار البدء تلقائيًا في الوقت المحدد.
• الجدول الزمني متاح على iPad وعلى iPhone Duo مفتوحًا.

توصيل المكسر
• يتعرّف maki على المكسر بمجرد توصيله عبر USB.
• في المرة الأولى يرشدك دليل مصوّر خطوة بخطوة خلال الإعداد، وبعدها تتحقق من كل شيء على شاشة واحدة.
• يظهر المكسر المتصل ومسار الإشارة أعلى كل شاشة.

المكسرات المدعومة
تعمل المؤثرات والتسجيل مع Allen & Heath Xone:96 الموصول عبر USB، ودعم مكسرات أخرى مخطط له.
تنزيل maki مجاني، وmaki Pro شراء لمرة واحدة.

الموقع: {site}
التواصل: admin@trailmagic.co.kr""")

L["zh-Hans"] = dict(asc="중국어(간체)", path="/zh-hans/",
subtitle="现场演出导航",
promo="计时器、录音机、效果器都不用再带了。剩余时间、演出流程、FX 和主输出录音，用手机上的一个应用全搞定。maki，你的现场演出导航。",
keywords="演出,时间表,阵容,倒计时,效果器,混音台,录音,打碟,流程,节拍,bpm",
whats_new="""全新混音台风格 FX
• 5 个标签共 18 种效果：DELAY、REVERB、MOD、FILTER 和 GLITCH。
• 新效果：Shift Echo、Multi Tap、Space 和 Chorus。
• Delay 有 5 种音色（Tape、BBD、Hi-Fi、Clean 和 Ghost），混响和回声更饱满、更顺滑。
• 选择效果和节拍，再用 LEVEL/DEPTH、TAP 和大号 ON 键来演奏。
• 按住生效的节拍键，适合快速加花；还可选择串联第二个效果。
• 效果卡片介绍每种声音，首次使用时有简短的引导。

混音台连接更简单
• 连接 Xone:96 的图示指南，每次连接都有快速检查。
• 每次录音前简短检查，没有主输出信号时会提示。
• 修复 MUTE ALL 和连接问题。

时间表
• 已保存的时间表可从现在开始，也可保留预定时间。
• 在展开的设备上以更大的布局显示时间表。""",
description="""计时器、录音机和效果器都可以留在家里。maki 把剩余时间、演出流程和时间表放在一个屏幕上；通过 USB 连接混音台后，FX 和主输出录音也一并搞定，全部在手机上完成。适用于 iPhone、iPad 和 iPhone Duo 的现场演出导航。

剩余时间一目了然
• 大圆环和倒计时显示演出及当前段落的剩余时间。
• 60、90、120、240 分钟预设，一键设定演出时长。
• 在计时器界面查看当前位置的天气和日出日落时间。

演出流程分段规划
• 在圆环上划分开场、渐强、高潮、收尾，拖动即可调整。
• 从 4 段开放格式开始，需要时再应用按风格推荐的流程。

不用笨重的效果器，一部手机就能加 FX
• 5 个标签共 18 种效果：DELAY、REVERB、MOD、FILTER 和 GLITCH。
• DELAY：Delay（Tape、BBD、Hi-Fi、Clean、Ghost 模式），以及 Echo、Dub Echo、Shift Echo、Multi Tap 和 Digi Echo。
• REVERB：Reverb 提供 9 种空间，从 Room、Plate 到 Shimmer、Spring，还有跟随节拍的长氛围效果 Space。
• MOD：Chorus、Flanger、Phaser。FILTER：Filter、Drive、Crush、Comp。GLITCH：Roll、Grain、FX-ONE。
• 操作方式与混音台效果器一致：选择效果、节拍、电平、TAP、ON/OFF。
• 节拍可选 1/4 拍到 4 拍，X-PAD 只在按住时生效。
• 可细调 feedback、mix 等参数，并串联第二个效果。
• 每种效果都有卡片介绍声音和适用场景，首次使用时有分步引导。

不用录音机，一部手机就能录音
• 将混音台主输出连同 FX 录制为 48 kHz/24-bit WAV 文件。
• 通过最近 30 秒的实时波形、整场概览和输入电平表查看录音状态。
• 录音时可添加标记并锁定屏幕。

在 DJ 台也看得清的大屏幕
• 在 iPad 和展开的 iPhone Duo 上，maki 会切换为带时间表的大屏布局。
• 折叠时，iPhone Duo 仍会在外屏上显示计时器。
• maki 运行时屏幕保持常亮。

演出时间随时间表自动调整
• 在一条时间线上管理阵容中的所有 DJ 和时段。
• 开始现场模式后，整个阵容按你点击的时刻重新排时。
• 始终显示下一位 DJ 和交接时间，也可设置在预定时间自动开始。
• 时间表适用于 iPad 和展开的 iPhone Duo。

混音台连接
• 通过 USB 连接后，maki 会自动识别混音台。
• 首次连接有分步图示引导，之后在一屏内即可快速检查。
• 每个界面顶部都会显示已连接的混音台和信号路径。

支持的混音台
FX 和录音适用于通过 USB 连接的 Allen & Heath Xone:96，更多混音台将陆续支持。
maki 可免费下载，maki Pro 为一次性购买。

网站：{site}
联系：admin@trailmagic.co.kr""")

L["zh-Hant"] = dict(asc="중국어(번체)", path="/zh-hant/",
subtitle="現場演出導航",
promo="計時器、錄音機、效果器都不用再帶了。剩餘時間、演出流程、FX 和主輸出錄音，用手機上的一個 App 全搞定。maki，你的現場演出導航。",
keywords="演出,時間表,陣容,倒數,效果器,混音台,錄音,打碟,流程,節拍,bpm",
whats_new="""全新混音台風格 FX
• 5 個分頁共 18 種效果：DELAY、REVERB、MOD、FILTER 和 GLITCH。
• 新效果：Shift Echo、Multi Tap、Space 和 Chorus。
• Delay 有 5 種音色（Tape、BBD、Hi-Fi、Clean 和 Ghost），殘響和回音更飽滿、更滑順。
• 選擇效果和節拍，再用 LEVEL/DEPTH、TAP 和大型 ON 鍵來演奏。
• 按住才生效的節拍鍵，適合快速加花；還可選擇串接第二個效果。
• 效果卡片介紹每種聲音，第一次使用時有簡短導覽。

混音台連接更簡單
• 連接 Xone:96 的圖解指南，每次連接都有快速檢查。
• 每次錄音前簡短檢查，沒有主輸出訊號時會提示。
• 修正 MUTE ALL 和連接問題。

時間表
• 已儲存的時間表可從現在開始，也可保留預定時間。
• 在展開的裝置上以更大的版面顯示時間表。""",
description="""計時器、錄音機和效果器都可以留在家裡。maki 把剩餘時間、演出流程和時間表放在同一個畫面；透過 USB 連接混音台後，FX 和主輸出錄音也一起搞定，全部用手機完成。適用於 iPhone、iPad 和 iPhone Duo 的現場演出導航。

剩餘時間一目了然
• 大圓環和倒數顯示演出及目前段落的剩餘時間。
• 60、90、120、240 分鐘預設，一鍵設定演出長度。
• 在計時器畫面查看目前位置的天氣與日出日落時間。

演出流程分段規劃
• 在圓環上劃分開場、漸強、高潮、收尾，拖曳即可調整。
• 從 4 段開放格式開始，需要時再套用依曲風推薦的流程。

不用笨重的效果器，一支手機就能加 FX
• 5 個分頁共 18 種效果：DELAY、REVERB、MOD、FILTER 和 GLITCH。
• DELAY：Delay（Tape、BBD、Hi-Fi、Clean、Ghost 模式），以及 Echo、Dub Echo、Shift Echo、Multi Tap 和 Digi Echo。
• REVERB：Reverb 提供 9 種空間，從 Room、Plate 到 Shimmer、Spring，還有跟隨節拍的長氛圍效果 Space。
• MOD：Chorus、Flanger、Phaser。FILTER：Filter、Drive、Crush、Comp。GLITCH：Roll、Grain、FX-ONE。
• 操作方式與混音台效果器一致：選擇效果、節拍、音量、TAP、ON/OFF。
• 節拍可選 1/4 拍到 4 拍，X-PAD 只在按住時生效。
• 可微調 feedback、mix 等參數，並串接第二個效果。
• 每種效果都有卡片介紹聲音和適用時機，第一次使用時有逐步導覽。

不用錄音機，一支手機就能錄音
• 將混音台主輸出連同 FX 錄製成 48 kHz/24-bit WAV 檔案。
• 透過最近 30 秒的即時波形、整場總覽和輸入音量表查看錄音狀態。
• 錄音時可加入標記並鎖定螢幕。

在 DJ 台也看得清楚的大螢幕
• 在 iPad 和展開的 iPhone Duo 上，maki 會切換成附有時間表的大畫面版面。
• 折起來時，iPhone Duo 仍會在外螢幕顯示計時器。
• maki 運作時螢幕會保持亮著。

演出時間隨時間表自動調整
• 在一條時間軸上管理陣容中的所有 DJ 和時段。
• 開始現場模式後，整個陣容會依你點擊的時刻重新排時。
• 隨時顯示下一位 DJ 和交接時間，也可設定在預定時間自動開始。
• 時間表適用於 iPad 和展開的 iPhone Duo。

混音台連接
• 透過 USB 連接後，maki 會自動辨識混音台。
• 第一次連接有逐步圖解引導，之後在一個畫面就能快速檢查。
• 每個畫面頂端都會顯示已連接的混音台和訊號路徑。

支援的混音台
FX 和錄音適用於透過 USB 連接的 Allen & Heath Xone:96，更多混音台將陸續支援。
maki 可免費下載，maki Pro 為一次性購買。

網站：{site}
聯絡：admin@trailmagic.co.kr""")

if __name__ == "__main__":
    out = {}
    bad = []
    for k, v in L.items():
        d = dict(v)
        d["description"] = d["description"].format(site=SITE + d["path"])
        d["marketing"] = SITE + d["path"]
        d["support"] = SITE + "/en/support/"
        for f, lim in (("subtitle", 30), ("promo", 170), ("keywords", 100), ("whats_new", 4000), ("description", 4000)):
            n = len(d[f]) if f != "keywords" else len(d[f].encode("utf-8"))
            if n > lim:
                bad.append(f"{k} {f} {n}>{lim}")
        out[k] = d
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "asc_i18n.json"), "w"), ensure_ascii=False, indent=1)
    for k, d in out.items():
        print(f'{k:8} sub={len(d["subtitle"]):2} promo={len(d["promo"]):3} kw={len(d["keywords"].encode())}b/{len(d["keywords"])}c desc={len(d["description"])} new={len(d["whats_new"])}')
    print("OVER LIMIT:", bad)
