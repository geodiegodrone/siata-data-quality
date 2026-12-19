# Validación interna · pérdida cuadrática o Brier

## Ganadores por corte

| Variable | Mes | Familia | Etapa | Parámetros | N1 | N2 | N3 | Pérdida1 | Pérdida2 | Pérdida3 | Media | Elegido |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | 1 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 0.3987712 | 0.4265339 | 0.2921694 | 0.3724915 | sí |
| t | 1 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 0.778132 | 0.5513128 | 0.3654511 | 0.5649653 | sí |
| t | 2 | Lineal | cantidad | alpha=1.0 | 168 | 168 | 168 | 0.5099596 | 0.6472303 | 0.506364 | 0.554518 | sí |
| t | 2 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.8081687 | 0.6488444 | 0.5241816 | 0.6603982 | sí |
| t | 3 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 0.3810839 | 0.3458136 | 0.4833059 | 0.4034011 | sí |
| t | 3 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.4883848 | 0.3799912 | 0.5018879 | 0.4567546 | sí |
| t | 4 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 0.3024555 | 0.3550348 | 0.753132 | 0.4702074 | sí |
| t | 4 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 0.3897691 | 0.3862308 | 0.647331 | 0.4744436 | sí |
| nivel | 1 | Lineal | cantidad | alpha=0.01 | 164 | 168 | 168 | 95.6999 | 10.77896 | 5.712873 | 36.93082 | sí |
| nivel | 1 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 164 | 168 | 168 | 27.42898 | 8.473286 | 9.979887 | 15.19697 | sí |
| nivel | 2 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 2.612653 | 2.360751 | 2.511454 | 2.494952 | sí |
| nivel | 2 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 2.478576 | 1.935208 | 2.187293 | 2.200359 | sí |
| nivel | 3 | Lineal | cantidad | alpha=10.0 | 168 | 168 | 168 | 2.389598 | 3.2187 | 2.78644 | 2.798246 | sí |
| nivel | 3 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 2.061529 | 3.15564 | 2.80232 | 2.673163 | sí |
| nivel | 4 | Lineal | cantidad | alpha=0.01 | 162 | 168 | 168 | 2790.308 | 1.508841 | 1.206015 | 908.6063 | sí |
| nivel | 4 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 162 | 168 | 168 | 3393.006 | 4.271203 | 2.037995 | 1105.877 | sí |
| radiacion | 1 | Lineal | cantidad | alpha=1.0 | 162 | 157 | 159 | 7039.895 | 5713.137 | 4511.917 | 5763.222 | sí |
| radiacion | 1 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 162 | 157 | 159 | 8225.154 | 6536.91 | 5857.717 | 6883.152 | sí |
| radiacion | 2 | Lineal | cantidad | alpha=10.0 | 160 | 156 | 168 | 10752.03 | 5563.338 | 10637.98 | 9040.055 | sí |
| radiacion | 2 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 160 | 156 | 168 | 10746.68 | 6778.766 | 10295.7 | 9311.229 | sí |
| radiacion | 3 | Lineal | cantidad | alpha=10.0 | 162 | 168 | 168 | 9142.145 | 9781.94 | 13435.34 | 10806.29 | sí |
| radiacion | 3 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 162 | 168 | 168 | 10237.51 | 10317.73 | 11551.75 | 10707.93 | sí |
| radiacion | 4 | Lineal | cantidad | alpha=0.01 | 162 | 168 | 162 | 5863.132 | 11509.92 | 13311.74 | 10243.9 | sí |
| radiacion | 4 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 162 | 168 | 162 | 5359.915 | 11921.8 | 10744.65 | 9373.581 | sí |
| p1 | 1 | Lineal | ocurrencia | C=1.0 | 168 | 168 | 168 | 0.04883157 | 0.04311579 | 0.003335236 | 0.03176087 | sí |
| p1 | 1 | Lineal | intensidad | alpha=1000.0 | 8 | 10 | 0 | 9.512621 | 25.37175 | — | 18.32325 | sí |
| p1 | 1 | Bosque | ocurrencia | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.04734222 | 0.04207577 | 0.002338947 | 0.03058565 | sí |
| p1 | 1 | Bosque | intensidad | min_samples_leaf=5, max_features=1.0 | 8 | 10 | 0 | 8.950721 | 22.58589 | — | 16.52582 | sí |
| p1 | 2 | Lineal | ocurrencia | C=100.0 | 168 | 168 | 168 | 0.1266261 | 0.0306469 | 0.07481873 | 0.07736392 | sí |
| p1 | 2 | Lineal | intensidad | alpha=1000.0 | 36 | 3 | 18 | 21.03097 | 31.59584 | 25.67949 | 23.05497 | sí |
| p1 | 2 | Bosque | ocurrencia | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.1128836 | 0.02866315 | 0.07475139 | 0.07209938 | sí |
| p1 | 2 | Bosque | intensidad | min_samples_leaf=5, max_features=1.0 | 36 | 3 | 18 | 19.84361 | 35.01068 | 24.83628 | 22.21851 | sí |
| p1 | 3 | Lineal | ocurrencia | C=100.0 | 168 | 168 | 168 | 0.03368985 | 0.05146144 | 0.09088729 | 0.05867953 | sí |
| p1 | 3 | Lineal | intensidad | alpha=1000.0 | 7 | 11 | 21 | 10.4317 | 4.122664 | 13.16404 | 10.12349 | sí |
| p1 | 3 | Bosque | ocurrencia | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 0.0263083 | 0.05654867 | 0.06432759 | 0.04906152 | sí |
| p1 | 3 | Bosque | intensidad | min_samples_leaf=15, max_features=1.0 | 7 | 11 | 21 | 10.76181 | 4.323101 | 11.58703 | 9.390116 | sí |
| p1 | 4 | Lineal | ocurrencia | C=0.01 | 168 | 168 | 162 | 0.04695545 | 0.08907546 | 0.06631559 | 0.06746249 | sí |
| p1 | 4 | Lineal | intensidad | alpha=100.0 | 9 | 16 | 14 | 16.66179 | 9.850306 | 35.55714 | 20.65028 | sí |
| p1 | 4 | Bosque | ocurrencia | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 162 | 0.0411941 | 0.06979003 | 0.06719763 | 0.0592999 | sí |
| p1 | 4 | Bosque | intensidad | min_samples_leaf=2, max_features=1.0 | 9 | 16 | 14 | 20.20159 | 7.882368 | 31.17859 | 19.08801 | sí |

## Búsqueda completa

| Variable | Mes | Familia | Etapa | Parámetros | N1 | N2 | N3 | Pérdida1 | Pérdida2 | Pérdida3 | Media | Elegido |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | 1 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 0.3987712 | 0.4265339 | 0.2921694 | 0.3724915 | sí |
| t | 1 | Lineal | cantidad | alpha=0.1 | 168 | 168 | 168 | 0.4004225 | 0.4276786 | 0.2916558 | 0.3732523 |  |
| t | 1 | Lineal | cantidad | alpha=1.0 | 168 | 168 | 168 | 0.4172618 | 0.4396741 | 0.2884847 | 0.3818069 |  |
| t | 1 | Lineal | cantidad | alpha=10.0 | 168 | 168 | 168 | 0.5243807 | 0.5199243 | 0.3060678 | 0.4501243 |  |
| t | 1 | Lineal | cantidad | alpha=100.0 | 168 | 168 | 168 | 1.025728 | 0.7529709 | 0.4904349 | 0.7563778 |  |
| t | 1 | Lineal | cantidad | alpha=1000.0 | 168 | 168 | 168 | 3.590197 | 2.28436 | 1.90583 | 2.593462 |  |
| t | 1 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 0.8780966 | 0.5315794 | 0.3627774 | 0.5908178 |  |
| t | 1 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 0.778132 | 0.5513128 | 0.3654511 | 0.5649653 | sí |
| t | 1 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 0.9265123 | 0.642983 | 0.4120089 | 0.6605014 |  |
| t | 1 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.6803424 | 0.6019373 | 0.419192 | 0.5671572 |  |
| t | 1 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 1.422863 | 0.7662633 | 0.6390402 | 0.9427221 |  |
| t | 1 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 1.048625 | 0.7868659 | 0.5752697 | 0.8035868 |  |
| t | 2 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 0.5041788 | 0.664546 | 0.5044825 | 0.5577358 |  |
| t | 2 | Lineal | cantidad | alpha=0.1 | 168 | 168 | 168 | 0.5046755 | 0.6628289 | 0.5046419 | 0.5573821 |  |
| t | 2 | Lineal | cantidad | alpha=1.0 | 168 | 168 | 168 | 0.5099596 | 0.6472303 | 0.506364 | 0.554518 | sí |
| t | 2 | Lineal | cantidad | alpha=10.0 | 168 | 168 | 168 | 0.5700375 | 0.5721587 | 0.5285276 | 0.556908 |  |
| t | 2 | Lineal | cantidad | alpha=100.0 | 168 | 168 | 168 | 0.941343 | 0.5569585 | 0.6825621 | 0.7269545 |  |
| t | 2 | Lineal | cantidad | alpha=1000.0 | 168 | 168 | 168 | 2.107539 | 1.064815 | 1.103311 | 1.425222 |  |
| t | 2 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 0.9274869 | 0.5708992 | 0.570631 | 0.6896724 |  |
| t | 2 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 0.8288053 | 0.6657046 | 0.5196814 | 0.6713971 |  |
| t | 2 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 0.9722915 | 0.5803213 | 0.6435023 | 0.7320384 |  |
| t | 2 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.8081687 | 0.6488444 | 0.5241816 | 0.6603982 | sí |
| t | 2 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 1.174013 | 0.666837 | 0.7175813 | 0.8528104 |  |
| t | 2 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 0.8505128 | 0.6186591 | 0.5428439 | 0.6706719 |  |
| t | 3 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 0.3810839 | 0.3458136 | 0.4833059 | 0.4034011 | sí |
| t | 3 | Lineal | cantidad | alpha=0.1 | 168 | 168 | 168 | 0.3813944 | 0.3458797 | 0.4829694 | 0.4034145 |  |
| t | 3 | Lineal | cantidad | alpha=1.0 | 168 | 168 | 168 | 0.3844883 | 0.3466005 | 0.4798236 | 0.4036375 |  |
| t | 3 | Lineal | cantidad | alpha=10.0 | 168 | 168 | 168 | 0.4131963 | 0.356898 | 0.462983 | 0.4110258 |  |
| t | 3 | Lineal | cantidad | alpha=100.0 | 168 | 168 | 168 | 0.5720097 | 0.4461842 | 0.5113576 | 0.5098505 |  |
| t | 3 | Lineal | cantidad | alpha=1000.0 | 168 | 168 | 168 | 1.08886 | 0.8149865 | 1.046686 | 0.9835108 |  |
| t | 3 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 0.5023942 | 0.3582789 | 0.5718967 | 0.4775232 |  |
| t | 3 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 0.5002968 | 0.3558802 | 0.554003 | 0.47006 |  |
| t | 3 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 0.5668549 | 0.3688834 | 0.5377805 | 0.4911729 |  |
| t | 3 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.4883848 | 0.3799912 | 0.5018879 | 0.4567546 | sí |
| t | 3 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 0.6908805 | 0.3997442 | 0.6499179 | 0.5801809 |  |
| t | 3 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 0.5042711 | 0.4139436 | 0.4969447 | 0.4717198 |  |
| t | 4 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 0.3024555 | 0.3550348 | 0.753132 | 0.4702074 | sí |
| t | 4 | Lineal | cantidad | alpha=0.1 | 168 | 168 | 168 | 0.3025935 | 0.3549901 | 0.7531057 | 0.4702298 |  |
| t | 4 | Lineal | cantidad | alpha=1.0 | 168 | 168 | 168 | 0.303981 | 0.3545998 | 0.7529226 | 0.4705011 |  |
| t | 4 | Lineal | cantidad | alpha=10.0 | 168 | 168 | 168 | 0.3181031 | 0.3546494 | 0.7566012 | 0.4764512 |  |
| t | 4 | Lineal | cantidad | alpha=100.0 | 168 | 168 | 168 | 0.4273178 | 0.4139135 | 0.8581378 | 0.5664564 |  |
| t | 4 | Lineal | cantidad | alpha=1000.0 | 168 | 168 | 168 | 0.9513431 | 0.775853 | 1.313122 | 1.013439 |  |
| t | 4 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 0.4579571 | 0.4360791 | 0.7699576 | 0.5546646 |  |
| t | 4 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 0.3866841 | 0.4917707 | 0.6975739 | 0.5253429 |  |
| t | 4 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 0.4720529 | 0.4183073 | 0.8386261 | 0.5763288 |  |
| t | 4 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.3724528 | 0.4314785 | 0.6614568 | 0.4884627 |  |
| t | 4 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 0.5399997 | 0.4341147 | 0.8602076 | 0.6114407 |  |
| t | 4 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 0.3897691 | 0.3862308 | 0.647331 | 0.4744436 | sí |
| nivel | 1 | Lineal | cantidad | alpha=0.01 | 164 | 168 | 168 | 95.6999 | 10.77896 | 5.712873 | 36.93082 | sí |
| nivel | 1 | Lineal | cantidad | alpha=0.1 | 164 | 168 | 168 | 97.22985 | 10.85549 | 5.729946 | 37.4641 |  |
| nivel | 1 | Lineal | cantidad | alpha=1.0 | 164 | 168 | 168 | 111.8373 | 11.60857 | 5.90197 | 42.56618 |  |
| nivel | 1 | Lineal | cantidad | alpha=10.0 | 164 | 168 | 168 | 219.9051 | 18.11461 | 7.586673 | 80.76451 |  |
| nivel | 1 | Lineal | cantidad | alpha=100.0 | 164 | 168 | 168 | 656.5258 | 53.07999 | 17.66667 | 239.1114 |  |
| nivel | 1 | Lineal | cantidad | alpha=1000.0 | 164 | 168 | 168 | 2308.513 | 346.1832 | 104.6154 | 908.6605 |  |
| nivel | 1 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 164 | 168 | 168 | 135.4341 | 13.01705 | 18.27828 | 54.93761 |  |
| nivel | 1 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 164 | 168 | 168 | 61.64934 | 6.72871 | 29.7579 | 32.48048 |  |
| nivel | 1 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 164 | 168 | 168 | 141.8031 | 18.28065 | 14.61558 | 57.56455 |  |
| nivel | 1 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 164 | 168 | 168 | 27.42898 | 8.473286 | 9.979887 | 15.19697 | sí |
| nivel | 1 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 164 | 168 | 168 | 153.1819 | 32.05874 | 17.88797 | 67.02576 |  |
| nivel | 1 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 164 | 168 | 168 | 40.51415 | 8.749265 | 8.728602 | 19.1612 |  |
| nivel | 2 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 2.612653 | 2.360751 | 2.511454 | 2.494952 | sí |
| nivel | 2 | Lineal | cantidad | alpha=0.1 | 168 | 168 | 168 | 2.615094 | 2.361755 | 2.51142 | 2.49609 |  |
| nivel | 2 | Lineal | cantidad | alpha=1.0 | 168 | 168 | 168 | 2.640119 | 2.372518 | 2.511781 | 2.508139 |  |
| nivel | 2 | Lineal | cantidad | alpha=10.0 | 168 | 168 | 168 | 2.91742 | 2.522727 | 2.559928 | 2.666692 |  |
| nivel | 2 | Lineal | cantidad | alpha=100.0 | 168 | 168 | 168 | 5.016102 | 4.037595 | 3.462302 | 4.172 |  |
| nivel | 2 | Lineal | cantidad | alpha=1000.0 | 168 | 168 | 168 | 18.08528 | 11.82704 | 8.594823 | 12.83571 |  |
| nivel | 2 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 2.478576 | 1.935208 | 2.187293 | 2.200359 | sí |
| nivel | 2 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 1.618899 | 3.096658 | 4.009059 | 2.908205 |  |
| nivel | 2 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 1.970963 | 3.015586 | 2.320443 | 2.435664 |  |
| nivel | 2 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 2.149312 | 2.213377 | 3.488892 | 2.617193 |  |
| nivel | 2 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 2.439895 | 5.641009 | 2.561659 | 3.547521 |  |
| nivel | 2 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 2.116043 | 3.372518 | 2.433762 | 2.640774 |  |
| nivel | 3 | Lineal | cantidad | alpha=0.01 | 168 | 168 | 168 | 2.478675 | 3.404697 | 2.791488 | 2.89162 |  |
| nivel | 3 | Lineal | cantidad | alpha=0.1 | 168 | 168 | 168 | 2.477375 | 3.402356 | 2.791266 | 2.890332 |  |
| nivel | 3 | Lineal | cantidad | alpha=1.0 | 168 | 168 | 168 | 2.465038 | 3.379806 | 2.789285 | 2.878043 |  |
| nivel | 3 | Lineal | cantidad | alpha=10.0 | 168 | 168 | 168 | 2.389598 | 3.2187 | 2.78644 | 2.798246 | sí |
| nivel | 3 | Lineal | cantidad | alpha=100.0 | 168 | 168 | 168 | 2.555187 | 3.04991 | 3.050412 | 2.88517 |  |
| nivel | 3 | Lineal | cantidad | alpha=1000.0 | 168 | 168 | 168 | 4.828932 | 4.744597 | 4.662803 | 4.745444 |  |
| nivel | 3 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 2.061529 | 3.15564 | 2.80232 | 2.673163 | sí |
| nivel | 3 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 1.972436 | 3.597655 | 2.528424 | 2.699505 |  |
| nivel | 3 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 2.125527 | 4.480754 | 2.915383 | 3.173888 |  |
| nivel | 3 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 2.076013 | 3.320337 | 3.595472 | 2.997274 |  |
| nivel | 3 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 2.118145 | 5.750965 | 3.656684 | 3.841931 |  |
| nivel | 3 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 1.950049 | 3.831831 | 2.92143 | 2.901104 |  |
| nivel | 4 | Lineal | cantidad | alpha=0.01 | 162 | 168 | 168 | 2790.308 | 1.508841 | 1.206015 | 908.6063 | sí |
| nivel | 4 | Lineal | cantidad | alpha=0.1 | 162 | 168 | 168 | 2790.901 | 1.50935 | 1.20627 | 908.7995 |  |
| nivel | 4 | Lineal | cantidad | alpha=1.0 | 162 | 168 | 168 | 2796.827 | 1.51443 | 1.208815 | 910.73 |  |
| nivel | 4 | Lineal | cantidad | alpha=10.0 | 162 | 168 | 168 | 2855.49 | 1.56399 | 1.233981 | 929.8382 |  |
| nivel | 4 | Lineal | cantidad | alpha=100.0 | 162 | 168 | 168 | 3353.459 | 1.967904 | 1.452026 | 1092.038 |  |
| nivel | 4 | Lineal | cantidad | alpha=1000.0 | 162 | 168 | 168 | 4865.654 | 3.953742 | 2.678156 | 1585.04 |  |
| nivel | 4 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 162 | 168 | 168 | 4749.529 | 3.08038 | 1.976132 | 1546.733 |  |
| nivel | 4 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 162 | 168 | 168 | 3909.066 | 31.89346 | 7.265741 | 1284.834 |  |
| nivel | 4 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 162 | 168 | 168 | 5074.788 | 1.841931 | 1.116413 | 1651.833 |  |
| nivel | 4 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 162 | 168 | 168 | 3656.624 | 11.89581 | 6.550199 | 1195.727 |  |
| nivel | 4 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 162 | 168 | 168 | 5177.482 | 1.617314 | 0.6587182 | 1685.009 |  |
| nivel | 4 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 162 | 168 | 168 | 3393.006 | 4.271203 | 2.037995 | 1105.877 | sí |
| radiacion | 1 | Lineal | cantidad | alpha=0.01 | 162 | 157 | 159 | 7083.357 | 5707.588 | 4519.464 | 5778.64 |  |
| radiacion | 1 | Lineal | cantidad | alpha=0.1 | 162 | 157 | 159 | 7077.345 | 5707.868 | 4518.622 | 5776.414 |  |
| radiacion | 1 | Lineal | cantidad | alpha=1.0 | 162 | 157 | 159 | 7039.895 | 5713.137 | 4511.917 | 5763.222 | sí |
| radiacion | 1 | Lineal | cantidad | alpha=10.0 | 162 | 157 | 159 | 7166.637 | 5865.599 | 4530.508 | 5862.437 |  |
| radiacion | 1 | Lineal | cantidad | alpha=100.0 | 162 | 157 | 159 | 9374.313 | 7552.87 | 5333.428 | 7431.913 |  |
| radiacion | 1 | Lineal | cantidad | alpha=1000.0 | 162 | 157 | 159 | 30808.79 | 24023.92 | 14646.01 | 23203.96 |  |
| radiacion | 1 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 162 | 157 | 159 | 8225.154 | 6536.91 | 5857.717 | 6883.152 | sí |
| radiacion | 1 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 162 | 157 | 159 | 7905.371 | 8146.333 | 6538.548 | 7529.861 |  |
| radiacion | 1 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 162 | 157 | 159 | 9116.71 | 7090.511 | 5608.997 | 7284.41 |  |
| radiacion | 1 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 162 | 157 | 159 | 8099.001 | 7606.911 | 6181.592 | 7299.574 |  |
| radiacion | 1 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 162 | 157 | 159 | 12096.41 | 8355.339 | 5871.107 | 8796.888 |  |
| radiacion | 1 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 162 | 157 | 159 | 11926.53 | 7999.252 | 6324.759 | 8773.259 |  |
| radiacion | 2 | Lineal | cantidad | alpha=0.01 | 160 | 156 | 168 | 10972.49 | 5291.414 | 10830.25 | 9092.027 |  |
| radiacion | 2 | Lineal | cantidad | alpha=0.1 | 160 | 156 | 168 | 10969.55 | 5294.037 | 10827.6 | 9090.98 |  |
| radiacion | 2 | Lineal | cantidad | alpha=1.0 | 160 | 156 | 168 | 10942.26 | 5320.071 | 10801.53 | 9081.301 |  |
| radiacion | 2 | Lineal | cantidad | alpha=10.0 | 160 | 156 | 168 | 10752.03 | 5563.338 | 10637.98 | 9040.055 | sí |
| radiacion | 2 | Lineal | cantidad | alpha=100.0 | 160 | 156 | 168 | 11253.55 | 7186.321 | 10973.93 | 9845.57 |  |
| radiacion | 2 | Lineal | cantidad | alpha=1000.0 | 160 | 156 | 168 | 16212.62 | 15339.68 | 13476.41 | 14981.5 |  |
| radiacion | 2 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 160 | 156 | 168 | 10746.68 | 6778.766 | 10295.7 | 9311.229 | sí |
| radiacion | 2 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 160 | 156 | 168 | 11636 | 5916.914 | 11711.38 | 9818.823 |  |
| radiacion | 2 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 160 | 156 | 168 | 11223.25 | 6749.052 | 10415.65 | 9500.831 |  |
| radiacion | 2 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 160 | 156 | 168 | 11261.96 | 5807.384 | 11616.12 | 9626.807 |  |
| radiacion | 2 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 160 | 156 | 168 | 11559.8 | 8392.078 | 10263.64 | 10088.89 |  |
| radiacion | 2 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 160 | 156 | 168 | 11823.95 | 6307.024 | 11103.72 | 9795.771 |  |
| radiacion | 3 | Lineal | cantidad | alpha=0.01 | 162 | 168 | 168 | 8976.848 | 9717.001 | 13768.4 | 10842.96 |  |
| radiacion | 3 | Lineal | cantidad | alpha=0.1 | 162 | 168 | 168 | 8978.318 | 9717.536 | 13764.78 | 10842.4 |  |
| radiacion | 3 | Lineal | cantidad | alpha=1.0 | 162 | 168 | 168 | 8993.051 | 9722.949 | 13729.33 | 10837.06 |  |
| radiacion | 3 | Lineal | cantidad | alpha=10.0 | 162 | 168 | 168 | 9142.145 | 9781.94 | 13435.34 | 10806.29 | sí |
| radiacion | 3 | Lineal | cantidad | alpha=100.0 | 162 | 168 | 168 | 10459.6 | 10414.24 | 12750.02 | 11216.97 |  |
| radiacion | 3 | Lineal | cantidad | alpha=1000.0 | 162 | 168 | 168 | 16355.38 | 12648.25 | 16892.45 | 15285.96 |  |
| radiacion | 3 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 162 | 168 | 168 | 9792.594 | 10438.33 | 12206.33 | 10824.71 |  |
| radiacion | 3 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 162 | 168 | 168 | 9439.937 | 10528.39 | 13100.09 | 11041.88 |  |
| radiacion | 3 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 162 | 168 | 168 | 10237.51 | 10317.73 | 11551.75 | 10707.93 | sí |
| radiacion | 3 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 162 | 168 | 168 | 9248.049 | 10360.63 | 12564.1 | 10742.04 |  |
| radiacion | 3 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 162 | 168 | 168 | 11396.32 | 9591.661 | 11947.71 | 10973.53 |  |
| radiacion | 3 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 162 | 168 | 168 | 9360.74 | 9955.201 | 12815.02 | 10726.58 |  |
| radiacion | 4 | Lineal | cantidad | alpha=0.01 | 162 | 168 | 162 | 5863.132 | 11509.92 | 13311.74 | 10243.9 | sí |
| radiacion | 4 | Lineal | cantidad | alpha=0.1 | 162 | 168 | 162 | 5863.55 | 11509.99 | 13313.45 | 10244.62 |  |
| radiacion | 4 | Lineal | cantidad | alpha=1.0 | 162 | 168 | 162 | 5867.744 | 11510.74 | 13330.44 | 10251.85 |  |
| radiacion | 4 | Lineal | cantidad | alpha=10.0 | 162 | 168 | 162 | 5910.75 | 11529.1 | 13497.24 | 10327.2 |  |
| radiacion | 4 | Lineal | cantidad | alpha=100.0 | 162 | 168 | 162 | 6352.894 | 12135.28 | 14924.95 | 11149.87 |  |
| radiacion | 4 | Lineal | cantidad | alpha=1000.0 | 162 | 168 | 162 | 10454.98 | 16933.06 | 21673.68 | 16360.97 |  |
| radiacion | 4 | Bosque | cantidad | min_samples_leaf=2, max_features=sqrt | 162 | 168 | 162 | 6206.295 | 11931.67 | 11667.07 | 9959.362 |  |
| radiacion | 4 | Bosque | cantidad | min_samples_leaf=2, max_features=1.0 | 162 | 168 | 162 | 5717.444 | 12589.49 | 11647.7 | 10016.64 |  |
| radiacion | 4 | Bosque | cantidad | min_samples_leaf=5, max_features=sqrt | 162 | 168 | 162 | 6352.754 | 12069.87 | 11970.3 | 10154.62 |  |
| radiacion | 4 | Bosque | cantidad | min_samples_leaf=5, max_features=1.0 | 162 | 168 | 162 | 5359.915 | 11921.8 | 10744.65 | 9373.581 | sí |
| radiacion | 4 | Bosque | cantidad | min_samples_leaf=15, max_features=sqrt | 162 | 168 | 162 | 7834.712 | 12435.68 | 12317.07 | 10881.67 |  |
| radiacion | 4 | Bosque | cantidad | min_samples_leaf=15, max_features=1.0 | 162 | 168 | 162 | 6265.859 | 11290.52 | 10662.79 | 9429.365 |  |
| p1 | 1 | Lineal | ocurrencia | C=0.001 | 168 | 168 | 168 | 0.04744809 | 0.05559182 | 0.004580732 | 0.03587355 |  |
| p1 | 1 | Lineal | ocurrencia | C=0.01 | 168 | 168 | 168 | 0.04741615 | 0.05068997 | 0.004081697 | 0.03406261 |  |
| p1 | 1 | Lineal | ocurrencia | C=0.1 | 168 | 168 | 168 | 0.05245848 | 0.04587478 | 0.003589637 | 0.0339743 |  |
| p1 | 1 | Lineal | ocurrencia | C=1.0 | 168 | 168 | 168 | 0.04883157 | 0.04311579 | 0.003335236 | 0.03176087 | sí |
| p1 | 1 | Lineal | ocurrencia | C=10.0 | 168 | 168 | 168 | 0.05098161 | 0.04299888 | 0.003278895 | 0.0324198 |  |
| p1 | 1 | Lineal | ocurrencia | C=100.0 | 168 | 168 | 168 | 0.05209001 | 0.04299677 | 0.003272319 | 0.03278636 |  |
| p1 | 1 | Lineal | intensidad | alpha=0.01 | 8 | 10 | 0 | 25.32207 | 34.6402 | — | 30.49881 |  |
| p1 | 1 | Lineal | intensidad | alpha=0.1 | 8 | 10 | 0 | 24.77374 | 34.58406 | — | 30.22392 |  |
| p1 | 1 | Lineal | intensidad | alpha=1.0 | 8 | 10 | 0 | 20.81528 | 34.03809 | — | 28.16128 |  |
| p1 | 1 | Lineal | intensidad | alpha=10.0 | 8 | 10 | 0 | 11.73881 | 31.23963 | — | 22.5726 |  |
| p1 | 1 | Lineal | intensidad | alpha=100.0 | 8 | 10 | 0 | 9.66222 | 29.69356 | — | 20.79074 |  |
| p1 | 1 | Lineal | intensidad | alpha=1000.0 | 8 | 10 | 0 | 9.512621 | 25.37175 | — | 18.32325 | sí |
| p1 | 1 | Bosque | ocurrencia | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 0.05042279 | 0.04392788 | 0.003478604 | 0.03260976 |  |
| p1 | 1 | Bosque | ocurrencia | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 0.05085043 | 0.04176208 | 0.003683321 | 0.03209861 |  |
| p1 | 1 | Bosque | ocurrencia | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 0.04671142 | 0.04341853 | 0.002559581 | 0.03089651 |  |
| p1 | 1 | Bosque | ocurrencia | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.04734222 | 0.04207577 | 0.002338947 | 0.03058565 | sí |
| p1 | 1 | Bosque | ocurrencia | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 0.05233821 | 0.04971119 | 0.00259373 | 0.03488104 |  |
| p1 | 1 | Bosque | ocurrencia | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 0.05404789 | 0.04479256 | 0.002119647 | 0.03365337 |  |
| p1 | 1 | Bosque | intensidad | min_samples_leaf=2, max_features=sqrt | 8 | 10 | 0 | 10.67642 | 24.75206 | — | 18.49622 |  |
| p1 | 1 | Bosque | intensidad | min_samples_leaf=2, max_features=1.0 | 8 | 10 | 0 | 11.78146 | 25.30997 | — | 19.2973 |  |
| p1 | 1 | Bosque | intensidad | min_samples_leaf=5, max_features=sqrt | 8 | 10 | 0 | 9.045198 | 23.39154 | — | 17.01539 |  |
| p1 | 1 | Bosque | intensidad | min_samples_leaf=5, max_features=1.0 | 8 | 10 | 0 | 8.950721 | 22.58589 | — | 16.52582 | sí |
| p1 | 1 | Bosque | intensidad | min_samples_leaf=15, max_features=sqrt | 8 | 10 | 0 | 9.421917 | 23.97144 | — | 17.50499 |  |
| p1 | 1 | Bosque | intensidad | min_samples_leaf=15, max_features=1.0 | 8 | 10 | 0 | 9.421917 | 23.97144 | — | 17.50499 |  |
| p1 | 2 | Lineal | ocurrencia | C=0.001 | 168 | 168 | 168 | 0.1815947 | 0.0225748 | 0.08944202 | 0.0978705 |  |
| p1 | 2 | Lineal | ocurrencia | C=0.01 | 168 | 168 | 168 | 0.1522455 | 0.02525248 | 0.07954637 | 0.08568145 |  |
| p1 | 2 | Lineal | ocurrencia | C=0.1 | 168 | 168 | 168 | 0.132257 | 0.02963922 | 0.07611866 | 0.07933828 |  |
| p1 | 2 | Lineal | ocurrencia | C=1.0 | 168 | 168 | 168 | 0.1275362 | 0.03069455 | 0.07502994 | 0.07775355 |  |
| p1 | 2 | Lineal | ocurrencia | C=10.0 | 168 | 168 | 168 | 0.126716 | 0.03065496 | 0.07484071 | 0.07740388 |  |
| p1 | 2 | Lineal | ocurrencia | C=100.0 | 168 | 168 | 168 | 0.1266261 | 0.0306469 | 0.07481873 | 0.07736392 | sí |
| p1 | 2 | Lineal | intensidad | alpha=0.01 | 36 | 3 | 18 | 25.67255 | 32.84251 | 25.43649 | 25.97537 |  |
| p1 | 2 | Lineal | intensidad | alpha=0.1 | 36 | 3 | 18 | 25.65683 | 32.83677 | 25.43679 | 25.96524 |  |
| p1 | 2 | Lineal | intensidad | alpha=1.0 | 36 | 3 | 18 | 25.50477 | 32.78116 | 25.43996 | 25.86727 |  |
| p1 | 2 | Lineal | intensidad | alpha=10.0 | 36 | 3 | 18 | 24.36503 | 32.35799 | 25.4784 | 25.1373 |  |
| p1 | 2 | Lineal | intensidad | alpha=100.0 | 36 | 3 | 18 | 22.37824 | 31.51435 | 25.68257 | 23.90256 |  |
| p1 | 2 | Lineal | intensidad | alpha=1000.0 | 36 | 3 | 18 | 21.03097 | 31.59584 | 25.67949 | 23.05497 | sí |
| p1 | 2 | Bosque | ocurrencia | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 0.1203289 | 0.02437632 | 0.07740043 | 0.07403522 |  |
| p1 | 2 | Bosque | ocurrencia | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 0.115837 | 0.02845415 | 0.07617717 | 0.07348945 |  |
| p1 | 2 | Bosque | ocurrencia | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 0.1229054 | 0.02376242 | 0.07722778 | 0.07463188 |  |
| p1 | 2 | Bosque | ocurrencia | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.1128836 | 0.02866315 | 0.07475139 | 0.07209938 | sí |
| p1 | 2 | Bosque | ocurrencia | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 0.1294609 | 0.02190669 | 0.07942167 | 0.07692975 |  |
| p1 | 2 | Bosque | ocurrencia | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 0.1172284 | 0.02757905 | 0.0751614 | 0.07332294 |  |
| p1 | 2 | Bosque | intensidad | min_samples_leaf=2, max_features=sqrt | 36 | 3 | 18 | 21.6291 | 36.54669 | 25.21009 | 23.54507 |  |
| p1 | 2 | Bosque | intensidad | min_samples_leaf=2, max_features=1.0 | 36 | 3 | 18 | 27.32665 | 38.63718 | 24.51884 | 27.03527 |  |
| p1 | 2 | Bosque | intensidad | min_samples_leaf=5, max_features=sqrt | 36 | 3 | 18 | 20.55061 | 31.97475 | 24.85964 | 22.51263 |  |
| p1 | 2 | Bosque | intensidad | min_samples_leaf=5, max_features=1.0 | 36 | 3 | 18 | 19.84361 | 35.01068 | 24.83628 | 22.21851 | sí |
| p1 | 2 | Bosque | intensidad | min_samples_leaf=15, max_features=sqrt | 36 | 3 | 18 | 20.71061 | 28.41692 | 25.28121 | 22.55955 |  |
| p1 | 2 | Bosque | intensidad | min_samples_leaf=15, max_features=1.0 | 36 | 3 | 18 | 21.12417 | 27.145 | 24.65209 | 22.55514 |  |
| p1 | 3 | Lineal | ocurrencia | C=0.001 | 168 | 168 | 168 | 0.04081533 | 0.05981446 | 0.1058835 | 0.06883775 |  |
| p1 | 3 | Lineal | ocurrencia | C=0.01 | 168 | 168 | 168 | 0.03905889 | 0.05485923 | 0.09983843 | 0.06458552 |  |
| p1 | 3 | Lineal | ocurrencia | C=0.1 | 168 | 168 | 168 | 0.03516835 | 0.05168917 | 0.09374917 | 0.06020223 |  |
| p1 | 3 | Lineal | ocurrencia | C=1.0 | 168 | 168 | 168 | 0.03386164 | 0.05146434 | 0.09127141 | 0.0588658 |  |
| p1 | 3 | Lineal | ocurrencia | C=10.0 | 168 | 168 | 168 | 0.0337057 | 0.05146141 | 0.0909236 | 0.0586969 |  |
| p1 | 3 | Lineal | ocurrencia | C=100.0 | 168 | 168 | 168 | 0.03368985 | 0.05146144 | 0.09088729 | 0.05867953 | sí |
| p1 | 3 | Lineal | intensidad | alpha=0.01 | 7 | 11 | 21 | 11.97253 | 5.154687 | 14.16676 | 11.23106 |  |
| p1 | 3 | Lineal | intensidad | alpha=0.1 | 7 | 11 | 21 | 11.97059 | 5.153527 | 14.16573 | 11.22983 |  |
| p1 | 3 | Lineal | intensidad | alpha=1.0 | 7 | 11 | 21 | 11.95137 | 5.142048 | 14.15557 | 11.21767 |  |
| p1 | 3 | Lineal | intensidad | alpha=10.0 | 7 | 11 | 21 | 11.78167 | 5.037923 | 14.06257 | 11.10776 |  |
| p1 | 3 | Lineal | intensidad | alpha=100.0 | 7 | 11 | 21 | 11.03842 | 4.529404 | 13.58728 | 10.57501 |  |
| p1 | 3 | Lineal | intensidad | alpha=1000.0 | 7 | 11 | 21 | 10.4317 | 4.122664 | 13.16404 | 10.12349 | sí |
| p1 | 3 | Bosque | ocurrencia | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 168 | 0.02600475 | 0.05812023 | 0.06907877 | 0.05106792 |  |
| p1 | 3 | Bosque | ocurrencia | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 168 | 0.02426499 | 0.06106368 | 0.07173006 | 0.05235291 |  |
| p1 | 3 | Bosque | ocurrencia | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 168 | 0.0263083 | 0.05654867 | 0.06432759 | 0.04906152 | sí |
| p1 | 3 | Bosque | ocurrencia | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 168 | 0.02585661 | 0.05843542 | 0.06709261 | 0.05046155 |  |
| p1 | 3 | Bosque | ocurrencia | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 168 | 0.02792495 | 0.05633655 | 0.06616688 | 0.05014279 |  |
| p1 | 3 | Bosque | ocurrencia | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 168 | 0.02889962 | 0.05658149 | 0.06341117 | 0.04963076 |  |
| p1 | 3 | Bosque | intensidad | min_samples_leaf=2, max_features=sqrt | 7 | 11 | 21 | 12.86878 | 4.338029 | 10.99898 | 9.455857 |  |
| p1 | 3 | Bosque | intensidad | min_samples_leaf=2, max_features=1.0 | 7 | 11 | 21 | 13.76303 | 5.182545 | 11.48835 | 10.11807 |  |
| p1 | 3 | Bosque | intensidad | min_samples_leaf=5, max_features=sqrt | 7 | 11 | 21 | 11.93672 | 4.862758 | 11.61888 | 9.770357 |  |
| p1 | 3 | Bosque | intensidad | min_samples_leaf=5, max_features=1.0 | 7 | 11 | 21 | 12.51141 | 6.110299 | 10.25267 | 9.489723 |  |
| p1 | 3 | Bosque | intensidad | min_samples_leaf=15, max_features=sqrt | 7 | 11 | 21 | 11.1551 | 3.930447 | 11.96589 | 9.553959 |  |
| p1 | 3 | Bosque | intensidad | min_samples_leaf=15, max_features=1.0 | 7 | 11 | 21 | 10.76181 | 4.323101 | 11.58703 | 9.390116 | sí |
| p1 | 4 | Lineal | ocurrencia | C=0.001 | 168 | 168 | 162 | 0.04867219 | 0.08588962 | 0.07040722 | 0.0682979 |  |
| p1 | 4 | Lineal | ocurrencia | C=0.01 | 168 | 168 | 162 | 0.04695545 | 0.08907546 | 0.06631559 | 0.06746249 | sí |
| p1 | 4 | Lineal | ocurrencia | C=0.1 | 168 | 168 | 162 | 0.05068878 | 0.08982724 | 0.06743877 | 0.06934091 |  |
| p1 | 4 | Lineal | ocurrencia | C=1.0 | 168 | 168 | 162 | 0.0512922 | 0.08995504 | 0.067858 | 0.06972396 |  |
| p1 | 4 | Lineal | ocurrencia | C=10.0 | 168 | 168 | 162 | 0.05130613 | 0.08997243 | 0.06790635 | 0.06975026 |  |
| p1 | 4 | Lineal | ocurrencia | C=100.0 | 168 | 168 | 162 | 0.05131047 | 0.08997423 | 0.06791124 | 0.06975391 |  |
| p1 | 4 | Lineal | intensidad | alpha=0.01 | 9 | 16 | 14 | 17.20777 | 9.993338 | 35.2745 | 20.7335 |  |
| p1 | 4 | Lineal | intensidad | alpha=0.1 | 9 | 16 | 14 | 17.20682 | 9.993023 | 35.27482 | 20.73326 |  |
| p1 | 4 | Lineal | intensidad | alpha=1.0 | 9 | 16 | 14 | 17.19745 | 9.989903 | 35.27797 | 20.73095 |  |
| p1 | 4 | Lineal | intensidad | alpha=10.0 | 9 | 16 | 14 | 17.11086 | 9.961822 | 35.30869 | 20.71048 |  |
| p1 | 4 | Lineal | intensidad | alpha=100.0 | 9 | 16 | 14 | 16.66179 | 9.850306 | 35.55714 | 20.65028 | sí |
| p1 | 4 | Lineal | intensidad | alpha=1000.0 | 9 | 16 | 14 | 16.59815 | 10.01093 | 36.48431 | 21.03432 |  |
| p1 | 4 | Bosque | ocurrencia | min_samples_leaf=2, max_features=sqrt | 168 | 168 | 162 | 0.04042721 | 0.07517701 | 0.06954845 | 0.06162321 |  |
| p1 | 4 | Bosque | ocurrencia | min_samples_leaf=2, max_features=1.0 | 168 | 168 | 162 | 0.04258092 | 0.08250831 | 0.07306456 | 0.06596677 |  |
| p1 | 4 | Bosque | ocurrencia | min_samples_leaf=5, max_features=sqrt | 168 | 168 | 162 | 0.04152306 | 0.07178254 | 0.06828535 | 0.06043688 |  |
| p1 | 4 | Bosque | ocurrencia | min_samples_leaf=5, max_features=1.0 | 168 | 168 | 162 | 0.04084021 | 0.07713439 | 0.06979689 | 0.06250367 |  |
| p1 | 4 | Bosque | ocurrencia | min_samples_leaf=15, max_features=sqrt | 168 | 168 | 162 | 0.0411941 | 0.06979003 | 0.06719763 | 0.0592999 | sí |
| p1 | 4 | Bosque | ocurrencia | min_samples_leaf=15, max_features=1.0 | 168 | 168 | 162 | 0.04344038 | 0.07543462 | 0.06842361 | 0.06236069 |  |
| p1 | 4 | Bosque | intensidad | min_samples_leaf=2, max_features=sqrt | 9 | 16 | 14 | 20.51916 | 7.975738 | 31.13269 | 19.18313 |  |
| p1 | 4 | Bosque | intensidad | min_samples_leaf=2, max_features=1.0 | 9 | 16 | 14 | 20.20159 | 7.882368 | 31.17859 | 19.08801 | sí |
| p1 | 4 | Bosque | intensidad | min_samples_leaf=5, max_features=sqrt | 9 | 16 | 14 | 20.122 | 8.991071 | 32.35292 | 19.94605 |  |
| p1 | 4 | Bosque | intensidad | min_samples_leaf=5, max_features=1.0 | 9 | 16 | 14 | 19.84978 | 8.845836 | 32.34526 | 19.8209 |  |
| p1 | 4 | Bosque | intensidad | min_samples_leaf=15, max_features=sqrt | 9 | 16 | 14 | 19.05922 | 9.452028 | 33.33335 | 20.24185 |  |
| p1 | 4 | Bosque | intensidad | min_samples_leaf=15, max_features=1.0 | 9 | 16 | 14 | 19.17899 | 9.13919 | 34.01054 | 20.38424 |  |
