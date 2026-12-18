# Auto-car
Autonomously driving car with object evasion and detection using a local visual model

# Full instructions

## Parts:
[Raspberry Pi Camera Module V2-8 Megapixel](https://www.amazon.com/Raspberry-Pi-Camera-Module-Megapixel/dp/B01ER2SKFS/ref=sr_1_1?crid=20HLH0NPRCRXI&dib=eyJ2IjoiMSJ9.xcGHKUAvFyj38GB3htWohANjwhU4wObc9nJdY9xzwthCr8x9tIZePPc5KnxtIUOETXH1NPtJMNXNYiKXety7uAHUzTskc0nmjrleaNzbxENdY2a8Kk_w1lghWqgH7NfH26Xk81tpYmB7gua8_cxD39scgUfas1x8uYl2jDaLO3nlEM4iAAv8Unx1jITtEFOdtakdu-uzcjw8rbQvZx13GeSjZKaqXXzhn3ZkPt4WBE2LC19Qir9ZcDffIj7B_5TC_Sa35sh97ZrTuDRQtnwXH37LmKGrKCn8IXviKcx5J-I.BPOlIyb_tWjn3ZQ1fMuka_RdTxiNRqTnDOj819-uIKY&dib_tag=se&keywords=Raspberry+Pi+Camera+V2+%28IMX219+sensor%29&qid=1792033915&s=electronics&sprefix=raspberry+pi+camera+v2+imx219+sensor+%2Celectronics%2C124&sr=1-1)
[HiLetgo PCA9685 16 Channel 12-Bit PWM Servo Motor Driver IIC Module for Arduino Robot](https://www.amazon.com/HiLetgo-PCA9685-Channel-12-Bit-Arduino/dp/B01D1D0CX2?crid=3FR7PAB8S2OGK&dib=eyJ2IjoiMSJ9.5Nj7XWK2hJqIRCgL29HsFSw496cASsdGzMSBUvGgmKxHJVPv2h2BMynkK181HJzF1EtuMiaLCStbRdCQmNaaoL-piGVT8C2TWZ8k7AWD4G_arxP6Apz-3gHHcQk_niubtF-l0Zc0AXcAjob01yDb1AZHjF2L69JipgUJR-yk165seTB1J4wNBmaq17FvhL7f8KsDBEsSKev3e3dBvaYOa2I3Pz-sfyUZBRX1pfhN8c7o_Vlyj7S-FUWg_JPhxgb6frLsUisiebMThZ8EjctQnrhGCuuAKy2qcsWZG7jTcWs.9rWl5cieRZmvt_VGpMmSOdh70VgPOgpTOOL47m1PiEQ&dib_tag=se&keywords=PCA9685&qid=1759417634&s=electronics&sprefix=pca9685,electronics,175&sr=1-5&linkCode=sl1&tag=donkey05-20&linkId=df05beeb5586cb01972548e14bd0ce5e&language=en_US&ref_=as_li_ss_tl)
[Losi 1/16 Mini-B 2WD Buggy Brushless RTR](https://www.amazon.com/Losi-Mini-B-Wheel-Brushless-LOS01024T2/dp/B0CMCCBS1P/ref=sr_1_1?crid=Q07GNRHSN0GN&dib=eyJ2IjoiMSJ9.Uydqx0b6NbMMPUvfgeX2tGNlH5Z3Qn4L2zbowsEu64wSFCfjdJ4OX_Hfw9Dkkfxtg485GrFtm5haoUT0S8wj1hPCGo2JvVzMhSkr1CCueEqdSXpNTFtok_9UUrcs7nqnRsxo2uLgk7bQWBc3ZxFQy5uaSl5okKlcmVE1kLzBuohEkf9Q77whZLKgFr4LRUOf0ex3QdB1_lQCjrfowWGJfMxFNUQW7uGF5bgf2gMn6VStFnT8LYkWpx7O6VqUEEzWD8Npg5nG3JCduPwpzeXridY0B9VGFgJI_cVS1ZPGY8A.bUskzwc0dn2BYsgtZtbzJRNUm_AmoWTp9w82nEDXu4s&dib_tag=se&keywords=Losi%2B1%2F16%2BMini-B%2B2WD%2BBuggy%2BBrushless%2BRTR&qid=1792035220&sprefix=losi%2B1%2F16%2Bmini-b%2B2wd%2Bbuggy%2Bbrushless%2Brtr%2Caps%2C190&sr=8-1&th=1)
[Any female to female jumper x 4](https://www.amazon.com/EDGELEC-Breadboard-1pin-1pin-Connector-Multicolored/dp/B07GD312VG/ref=sr_1_4?crid=2B27BUZOSJ0FX&dib=eyJ2IjoiMSJ9.tjHxIQLJsk16_0YVtUGN6XMtf2Ak6MxYe4scU208NM27BxFpIzo4AXHCU9VZ3vdrKaWrj4nvZ0CHD8liQchqfvvWupT1nZth0AQULXI6xt3UjyZ_fFV5uXFBZkqfW0WxLO2iUurBe1cphbj7CIU8y11iQaec9D37FtYZi-6Bm9K5FWp0BcSSdx-YAiVXK-KazEBek0eWK5fdhIzhpLoKDJkwDm8jHx--AahIX40JfftH_XJdKlUMSYslndvX13XKv_sLc7GKqLO04In4g2i--4EhM09IR5fD9g3y6vQUoUI.DOSYyBMjyYmMX_7TIrZumUfICQ7DdCHGzZR3s5iG4fs&dib_tag=se&keywords=female%2Bto%2Bfemale%2Bjumper&qid=1797568899&s=electronics&sprefix=feemale%2Bto%2Bfemale%2Bjumper%2Celectronics%2C127&sr=1-4&th=1)
[Generic zip ties, but I recommend smaller ones to fit the the holes of the 3d-printed part](https://www.amazon.com/Tensile-Strength-indoor-outdoor-Skalon/dp/B09PJ8L58G/ref=sr_1_4?crid=1A1IWM1R7WEGJ&dib=eyJ2IjoiMSJ9.ZPH2FNYyRHIIiL9r0q8BQoDQKTi6-5TrGe4Uy306s8kAe5ll1Y1Fs6J0ClCOkh_gNilLsC7K5kYzy6jS5LKKCHH7VSBugH3kGcKKEaEwtT1y605RXcFGgO7KAlAAvTRspasuJOmH1VbgG6eGvozaWLVsCKmwhE1ojifZFdDH26PYpygu0vSpWXbTfl3_HK_OwQFGLaTM_ZFI0nW1h-99Et_jygtaqM-PoOcNPxtbjbH0RxgE0d3Fa29g1EfmJ-8d8TtcO82LcJHs8blSvVL8nKJPSLKcewHv1n0BtNHaojE.p72juqSAjgp89fKx4aPDgmNsd8SkvN2LitPbfZYsM50&dib_tag=se&keywords=zip%2Bties&qid=1797570391&s=electronics&sprefix=zip%2B%2Celectronics%2C181&sr=1-4&th=1)
[NVIDIA Jetson Nano Developer Kit](https://www.amazon.com/NVIDIA-Jetson-Nano-Developer-945-13450-0000-100/dp/B084DSDDLT/ref=sr_1_2_mod_primary_new?crid=2JTKOH3X4GS58&dib=eyJ2IjoiMSJ9.UROoGsUeBUJnpW20MgKc66DnwDiPauVMUxkDG26DpTeo1i7yaldIjTyqr_bItGbhiFEQL1wCoGMcrb5m3IdbW7QbkGHYijQnxw3MawzeuqOrYY7jTOlpHQXpNNyDwc25-ezC-kXTvhVWjapQd2Z27jAbI-peQgq8n_yoZ6gjCYGTxDXsgOCW9taSXedN1Fw0Q9JPW2KTL7fXLlQKFGG4oaFwaKFQq64a_hOsu7Dqbu2NDhxjOwK935DoCzxHvOx7uuwIbdINrQ7X1UZuQ-6hFpCtSvxKI2m3vzF19U07V6o.yaPdNOFUW99415ArwAJ1qMEqWVzInxEFLcU2it1J8iY&dib_tag=se&keywords=jetson+nano+p3450&qid=1797568953&s=electronics&sbo=RZvfv%2F%2FHxDF%2BO5021pAnSA%3D%3D&sprefix=jetson+nano+p3450%2Celectronics%2C122&sr=1-2)
(you will also need to setup jetson as well as communicate to it, so I recommend following https://developer.nvidia.com/embedded/learn/get-started-jetson-nano-devkit for the setup, I personally used usb keyboard and monitor with hdmi, and micro-usb for power, but you could communicate via ethernet cable as well as via usb to micro usb data cable, and you definetly need an sd card`)
You will also need to 3d print a part in 3d-models/
# Progress
## step 1 - 3d-printing
First I 3d-printed the only part I need
![](pics/telegram-cloud-photo-size-2-5271568870168797275-y.jpg)
![](pics/telegram-cloud-photo-size-2-5271568870168797276-y.jpg)
## step 2 - jetson setup (FAIL)
Put the [image](https://developer.nvidia.com/jetson-nano-sd-card-image) on the sd card, following the instructions [here](https://developer.nvidia.com/embedded/learn/get-started-jetson-nano-devkit#write)
Then hook up the keyborad and a monitor to jetson, and power it with 5V/2A micro-usb, then finish the startup
## step 3 - wiring

Take the stock receiver out of the car. The PCA9685 takes its place, driven by the Jetson over two I2C wires.

**Jetson Nano 40-pin header → PCA9685 small header (VCC / GND / SDA / SCL)**

| Jetson Nano | Jetson pin | PCA9685 pin |
| --- | --- | --- |
| 3.3V | 1 | VCC |
| I2C bus 1 SDA | 3 | SDA |
| I2C bus 1 SCL | 5 | SCL |
| GND | 6 | GND |

**Car side (channel terminal blocks)**

Both leads are ordinary 3-wire Spektrum/JR servo plugs, and on that plug the signal wire is always in the same slot no matter what colors a maker used. So when colors are not a standard one, hold the two plugs side by side and compare slots.

- **CH0 = steering** — Spektrum SX108 servo (brown/red/yellow, the Spektrum/JR convention): **yellow → CH0 signal, red → V+, brown → GND**.
- **CH1 = throttle** — Spektrum Firma 6000KV motor/ESC (SPMXSEM0503), black/orange/grey lead: the wire in the same slot as the servo's yellow → **CH1 signal**, the wire in the red's slot → **V+**, the wire in the brown's slot → **GND**. Meter check: about 6V between plus and minus with the car switched on and the battery connected, about 0V on the signal wire. If you mix up signal and minus nothing burns — the ESC just refuses to arm.
- Leave the three fat wires between the motor and the ESC alone (they can also be black/orange/grey) — those are the brushless phase wires. If the car drives backwards in software, swap any two of them.
- The V+ rail is fed by the ESC's BEC, spec 6V/1A, and that is what drives the steering servo — it fits the 6V limit of V+ and of the servo. The car's on/off switch gates this rail, so the servo is dead when the car is switched off even while the Jetson is still running. If you ever swap the ESC, keep its BEC at 6V — some Firma ESCs can be programmed to 8.4V, which is too much for V+ and the servo. The motor still runs straight off the car battery, exactly as before.

![](pics/telegram-cloud-photo-size-2-5271568870168797286-y.jpg)
**important**

- One shared ground: Jetson GND, PCA9685 GND and ESC GND are all tied together.
- The Jetson 3.3V pin powers only the PCA9685 chip, never the servo. Do not run more than 6V into V+.
- Camera: Pi V2 ribbon into a Jetson CSI port, the pins must face inside the jetson
- Jetson power: micro-usb (5V/2A)

## step 4 - assembly

then use zip ties to tie the PCA9685 and jetson onto the deck and then mount the deck on the chassi as its shown on the picture
![progress](pics/telegram-cloud-photo-size-2-5271568870168797274-y.jpg)

## step 4 - first movement (FUTURE)


