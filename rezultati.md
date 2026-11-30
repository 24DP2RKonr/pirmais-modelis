# Rezultāti

## Kas ir šie dati un no kurienes tie nāk?

Dati ir no UCI mašīnmācīšanās krātuves kopas "Heart Disease" (saite failā `dati/AVOTS.txt`). Tajā ir 303 rindas un 14 kolonnas. Viena rinda ir viens pacients: vecums, dzimums, sāpju veids krūtīs (`cp`), holesterīns (`chol`), izmeklējumu rezultāti un diagnoze (`num`, no 0 līdz 4).

## Kas ar datiem bija nepareizi, un ko es ar tiem izdarīju?

- Četrās rindās trūka `ca` (iekrāsoto asinsvadu skaits), divās trūka `thal` (izotopu testa rezultāts). Šīs **6 rindas izmetu**, jo medicīnisku mērījumu nevar droši uzminēt un tās ir tikai 2 % datu.
- Dublikātus pārbaudīju, to bija **0**.
- Tukšo vērtību dēļ `ca` un `thal` nolasījās kā decimālskaitļi, pārvērtu tos par veseliem skaitļiem.
- No `num` izveidoju kolonnu `slimiba` (0 = nav, 1 = ir) un `num` izmetu, lai modelis neredzētu atbildi.

Sākumā bija **303** rindas, beigās palika **297**.

## Ko modelis prognozē un cik labi?

Lēmumu koks prognozē, vai pacientam ir sirds slimība. Treniņā bija 237 rindas, testā 60.

| | Precizitāte | Pareizi |
|---|---|---|
| Modelis | 80,0 % | 48 no 60 |
| Bāzes līnija (vienmēr "nav slimības") | 53,3 % | 32 no 60 |

Starpība ir 16 pacienti jeb 26,7 procentpunkti, tāpēc tā ir vērā ņemama un diez vai radusies tikai nejauši. Testā tomēr ir tikai 60 rindu, un viena rinda ir 1,7 procentpunkti, tāpēc 80 % ir aptuvens skaitlis. Modelis kļūdījās 12 reizes: 6 veselos nosauca par slimiem un **6 slimos palaida garām**.

## Kuras divas kolonnas bija svarīgākās, un vai tas ir loģiski?

`thal` (0,494) un `cp` (0,272). Tas ir loģiski: `thal` ir sirds izmeklējuma rezultāts un `cp` ir sāpju veids krūtīs, abi tieši saistīti ar sirdi. Svarīgums rāda tikai to, ko izmantoja šis koks, nevis to, kas slimību izraisa.

## Viena rinda, kurā modelis kļūdījās

Faila `tirs.csv` 244. rinda (skaitot virsrakstu):

`age=67, sex=1, cp=4, trestbps=120, chol=237, fbs=0, restecg=0, thalach=71, exang=0, oldpeak=1.0, slope=2, ca=0, thal=3`

Patiesībā slimība **ir**, modelis teica, ka **nav**. Koks gāja pa ceļu `thal <= 4.5`, `ca <= 0.5`, `oldpeak <= 3.2` un šajā zarā vienmēr atbild "nav". Uz sāpju veidu (`cp=4`) un maksimālo pulsu (`thalach=71`, zemākais visos datos) tas šajā zarā neskatās. Manuprāt, tāpēc tas palaida garām brīdinājuma pazīmes: trīs jautājumi ir par maz šādam pacientam.

## Ko ar šo modeli NEDRĪKST darīt?

To nedrīkst lietot, lai izlemtu, vai pacientu ar sāpēm krūtīs sūtīt pie kardiologa vai laist mājās. Testā tas palaida garām 6 no 28 slimajiem (21 %), un katrs no viņiem paliktu bez ārstēšanas. Turklāt tas mācījies tikai no 237 pacientiem, no kuriem lielākā daļa ir vīrieši, tāpēc citiem cilvēkiem kļūdu var būt vēl vairāk.

## Pašvērtējums

Izdevās izveidot pilnu ķēdi no neapstrādātiem datiem līdz modelim, kas pārspēj bāzes līniju. Neizdevās panākt, lai modelis nepalaiž garām slimus pacientus, un testa kopa bija maza. Nākamreiz izmantotu šķērsvalidāciju, lai precizitāte nebūtu atkarīga no viena nejauša sadalījuma.
