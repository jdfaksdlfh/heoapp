# -*- coding: utf-8 -*-
"""Dữ liệu công thức Giải tích gốc (seed data)."""
from __future__ import annotations

from typing import Any

from data.catalog import normalize_ascii

def F(
    id: str,
    topic: str,
    section: str,
    name: str,
    latex: str,
    statement: str,
    *,
    symbols: list[tuple[str, str]] | None = None,
    conditions: list[str] | None = None,
    examples: list[tuple[str, list[str], str]] | None = None,
    tags: list[str] | None = None,
) -> dict[str, Any]:
    """Compact formula builder. Examples are (problem, steps, answer)."""
    return {
        'id': id,
        'topicId': topic,
        'chapterId': section,
        'name': name,
        'nameAscii': normalize_ascii(name),
        'latex': latex,
        'statementText': statement,
        'symbols': [{'symbol': s, 'meaning': m} for s, m in (symbols or [])],
        'conditions': list(conditions or []),
        'examples': [
            {'problemLatex': p, 'stepsLatex': list(st), 'answerLatex': a}
            for p, st, a in (examples or [])
        ],
        'tags': list(tags or []),
        'source': 'seed',
        'quizAnswerLatex': None,
    }


SEED_FORMULAS: list[dict[str, Any]] = []

# ---------------------------------------------------------------- CHƯƠNG 1
SEED_FORMULAS += [
    F(
        'dinh-nghia-gioi-han-day-so', 'c1-gioi-han', 'c1-day-so',
        'Định nghĩa giới hạn dãy số (ε–N)',
        r'\lim_{n\to\infty} a_n = L \iff \forall \varepsilon>0,\ \exists N\in\mathbb{N}:\ \forall n>N,\ |a_n-L|<\varepsilon',
        'Dãy số (aₙ) có giới hạn L khi n dần tới vô cực nếu với mọi số dương ε đều tồn tại chỉ số N sao cho từ N trở đi, khoảng cách giữa aₙ và L nhỏ hơn ε.',
        symbols=[
            (r'a_n', 'số hạng tổng quát thứ n của dãy'),
            (r'L', 'giới hạn của dãy (một số thực)'),
            (r'\varepsilon', 'sai số dương tuỳ ý, nhỏ bao nhiêu cũng được'),
            (r'N', 'chỉ số ngưỡng, phụ thuộc vào ε'),
        ],
        conditions=[
            'Dãy số xác định với mọi n đủ lớn',
            r'ε > 0 chọn tuỳ ý trước, sau đó mới chọn N = N(ε)',
        ],
        examples=[(
            r'Chứng minh $\lim_{n\to\infty}\dfrac{1}{n}=0$ theo định nghĩa.',
            [
                r'Với $\varepsilon>0$ tuỳ ý, ta cần $\left|\dfrac{1}{n}-0\right|=\dfrac{1}{n}<\varepsilon$.',
                r'Chọn $N=\left\lfloor\dfrac{1}{\varepsilon}\right\rfloor+1$. Khi đó $n>N \Rightarrow n>\dfrac{1}{\varepsilon} \Rightarrow \dfrac{1}{n}<\varepsilon$.',
                r'Vậy mọi số hạng từ chỉ số $N+1$ trở đi đều cách $0$ ít hơn $\varepsilon$, nên $\lim a_n=0$.',
            ],
            r'0',
        )],
        tags=['định nghĩa', 'epsilon-N', 'dãy số', 'giới hạn'],
    ),
    F(
        'nguyen-ly-kep', 'c1-gioi-han', 'c1-day-so',
        'Nguyên lý kẹp (Squeeze theorem)',
        r'a_n\le b_n\le c_n\ \ \forall n\ge n_0,\qquad \lim_{n\to\infty}a_n=\lim_{n\to\infty}c_n=L\ \Rightarrow\ \lim_{n\to\infty}b_n=L',
        'Nếu dãy (bₙ) bị kẹp giữa hai dãy (aₙ) và (cₙ) cùng tiến tới L thì bₙ cũng tiến tới L. Dùng khi không tính trực tiếp được giới hạn.',
        symbols=[
            (r'a_n,\ c_n', 'hai dãy chặn dưới và chặn trên, cùng giới hạn L'),
            (r'b_n', 'dãy cần tìm giới hạn'),
            (r'L', 'giới hạn chung'),
        ],
        conditions=[
            r'Bất đẳng thức $a_n\le b_n\le c_n$ đúng với mọi $n$ đủ lớn',
            r'Giới hạn của hai dãy chặn phải bằng nhau và hữu hạn',
        ],
        examples=[(
            r'Tính $\lim_{n\to\infty}\dfrac{\sin n}{n}$.',
            [
                r'Vì $|\sin n|\le 1$ nên $0\le \left|\dfrac{\sin n}{n}\right|\le \dfrac{1}{n}$.',
                r'Ta có $\lim_{n\to\infty}0=0$ và $\lim_{n\to\infty}\dfrac{1}{n}=0$.',
                r'Theo nguyên lý kẹp, $\lim_{n\to\infty}\left|\dfrac{\sin n}{n}\right|=0$, suy ra $\lim_{n\to\infty}\dfrac{\sin n}{n}=0$.',
            ],
            r'0',
        )],
        tags=['kẹp', 'squeeze', 'giới hạn', 'dãy số'],
    ),
    F(
        'gioi-han-dac-biet-luong-giac', 'c1-gioi-han', 'c1-vo-cung-be',
        'Giới hạn đặc biệt: sin x / x và số e',
        r'\lim_{x\to 0}\frac{\sin x}{x}=1,\qquad \lim_{x\to 0}\frac{1-\cos x}{x^2}=\frac{1}{2},\qquad \lim_{n\to\infty}\left(1+\frac{1}{n}\right)^n=e',
        'Ba giới hạn nền tảng của Giải tích: sin x chia x tiến tới 1 khi x tiến tới 0; (1 − cos x) chia x² tiến tới 1/2; và (1 + 1/n)ⁿ tiến tới số e.',
        symbols=[
            (r'x', 'góc đo bằng radian'),
            (r'e', 'số Euler, e ≈ 2,71828'),
        ],
        conditions=[
            r'x → 0 và x đo bằng radian (không dùng độ)',
            r'Có thể thay $x$ bởi $u(x)$ miễn là $u(x)\to 0$',
        ],
        examples=[(
            r'Tính $\lim_{x\to 0}\dfrac{\sin 3x}{x}$.',
            [
                r'Nhân tử và mẫu cho 3: $\dfrac{\sin 3x}{x}=3\cdot\dfrac{\sin 3x}{3x}$.',
                r'Đặt $u=3x\to 0$, ta có $\lim_{u\to 0}\dfrac{\sin u}{u}=1$.',
                r'Do đó giới hạn bằng $3\cdot 1=3$.',
            ],
            r'3',
        )],
        tags=['giới hạn đặc biệt', 'sin x/x', 'số e', 'vô cùng bé', 'lượng giác'],
    ),
    F(
        'vo-cung-be-tuong-duong', 'c1-gioi-han', 'c1-vo-cung-be',
        'Vô cùng bé tương đương (x → 0)',
        r'\sin x\sim x,\quad \tan x\sim x,\quad e^x-1\sim x,\quad \ln(1+x)\sim x,\quad 1-\cos x\sim\frac{x^2}{2},\quad (1+x)^\alpha-1\sim\alpha x',
        'Khi x tiến tới 0, mỗi hàm sơ cấp có thể thay bằng vô cùng bé tương đương đơn giản hơn để khử dạng vô định 0/0.',
        symbols=[
            (r'\sim', 'tương đương: tỉ số tiến tới 1'),
            (r'\alpha', 'số mũ thực bất kỳ'),
        ],
        conditions=[
            r'$x\to 0$ (hoặc $f(x)\to 0$ khi thay $x$ bởi $f(x)$)',
            'Chỉ thay tương đương cho thừa số trong tích/thương; với tổng/hiệu phải khai triển đến bậc cần thiết',
        ],
        examples=[(
            r'Tính $\lim_{x\to 0}\dfrac{\ln(1+3x)}{x}$.',
            [
                r'Khi $x\to 0$ thì $3x\to 0$, nên $\ln(1+3x)\sim 3x$.',
                r'Thay vào: $\dfrac{\ln(1+3x)}{x}\sim \dfrac{3x}{x}=3$.',
                r'Vậy giới hạn bằng $3$.',
            ],
            r'3',
        )],
        tags=['vô cùng bé', 'VCB', 'tương đương', 'khai triển', "L'Hôpital"],
    ),
    F(
        'quy-tac-ngat-bac', 'c1-gioi-han', 'c1-vo-cung-be',
        'Quy tắc ngắt bậc (bậc tăng trưởng)',
        r'\ln^{\alpha}x\ll x^{\beta}\ll e^{\gamma x}\qquad (x\to+\infty,\ \alpha>0,\ \beta>0,\ \gamma>0)',
        'Khi x tiến tới dương vô cực, hàm logarit tăng chậm hơn mọi luỹ thừa dương, và luỹ thừa tăng chậm hơn mọi hàm mũ. Dùng để bỏ số hạng tăng chậm khi tính giới hạn vô cực.',
        symbols=[
            (r'\ll', 'nhỏ hơn nhiều về tốc độ tăng trưởng'),
            (r'\alpha,\beta,\gamma', 'các số mũ dương'),
        ],
        conditions=[
            r'$x\to+\infty$ (không áp dụng cho $x\to 0$ hoặc $x\to-\infty$ với $x^\beta$)',
            'Trong tổng/hiệu, giữ lại số hạng có tốc độ tăng lớn nhất',
        ],
        examples=[(
            r'Tính $\lim_{x\to+\infty}\dfrac{x^2+\ln x}{3x^2+e^x}$.',
            [
                r'Chia cả tử và mẫu cho $e^x$: $\dfrac{x^2e^{-x}+e^{-x}\ln x}{3x^2e^{-x}+1}$.',
                r'Theo ngắt bậc, $x^2e^{-x}\to 0$ và $e^{-x}\ln x\to 0$ khi $x\to+\infty$.',
                r'Vậy giới hạn bằng $\dfrac{0+0}{0+1}=0$.',
            ],
            r'0',
        )],
        tags=['ngắt bậc', 'tăng trưởng', 'giới hạn vô cực', 'logarit', 'hàm mũ'],
    ),
    F(
        'dinh-nghia-gioi-han-ham-so', 'c1-gioi-han', 'c1-ham-so',
        'Định nghĩa giới hạn hàm số (ε–δ)',
        r'\lim_{x\to a} f(x)=L \iff \forall\varepsilon>0,\ \exists\delta>0:\ 0<|x-a|<\delta\Rightarrow |f(x)-L|<\varepsilon',
        'Hàm f có giới hạn L khi x tiến tới a nếu với mọi ε > 0 đều có δ > 0 sao cho hễ x nằm trong khoảng δ quanh a (nhưng khác a) thì f(x) cách L ít hơn ε.',
        symbols=[
            (r'a', 'điểm tiến tới (có thể không thuộc tập xác định)'),
            (r'L', 'giới hạn của hàm số'),
            (r'\varepsilon', 'sai số cho trước'),
            (r'\delta', 'bán kính lân cận của a'),
        ],
        conditions=[
            r'$f$ xác định trên một lân cận bị thủng của $a$',
            r'Điều kiện $0<|x-a|$ nghĩa là không xét giá trị tại $x=a$',
        ],
        examples=[(
            r'Chứng minh $\lim_{x\to 2}(2x+1)=5$ theo định nghĩa.',
            [
                r'Ta có $|(2x+1)-5|=|2x-4|=2|x-2|$.',
                r'Với $\varepsilon>0$ tuỳ ý, chọn $\delta=\dfrac{\varepsilon}{2}>0$.',
                r'Khi $0<|x-2|<\delta$ thì $|(2x+1)-5|=2|x-2|<2\delta=\varepsilon$. Vậy giới hạn bằng $5$.',
            ],
            r'5',
        )],
        tags=['định nghĩa', 'epsilon-delta', 'giới hạn hàm số'],
    ),
    F(
        'gioi-han-mot-phia', 'c1-gioi-han', 'c1-ham-so',
        'Giới hạn một phía & điều kiện tồn tại',
        r'\lim_{x\to a}f(x)=L\iff \lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=L',
        'Giới hạn hai phía của f tại a tồn tại khi và chỉ khi giới hạn bên trái và bên phải đều tồn tại và bằng nhau.',
        symbols=[
            (r'a^-', 'x tiến tới a từ bên trái (x < a)'),
            (r'a^+', 'x tiến tới a từ bên phải (x > a)'),
        ],
        conditions=[
            'Cần xét cả hai phía với các hàm chứa giá trị tuyệt đối, căn thức, phần nguyên hoặc hàm ghép',
        ],
        examples=[(
            r'Xét $\lim_{x\to 1}\dfrac{|x-1|}{x-1}$.',
            [
                r'Với $x>1$: $|x-1|=x-1$ nên $\dfrac{|x-1|}{x-1}=1 \Rightarrow \lim_{x\to 1^+}f(x)=1$.',
                r'Với $x<1$: $|x-1|=1-x$ nên $\dfrac{|x-1|}{x-1}=-1 \Rightarrow \lim_{x\to 1^-}f(x)=-1$.',
                r'Hai giới hạn một phía khác nhau ($1\ne -1$), do đó giới hạn hai phía không tồn tại.',
            ],
            r'Không tồn tại',
        )],
        tags=['một phía', 'trái phải', 'giới hạn hàm số'],
    ),
    F(
        'quy-tac-lhopital', 'c1-gioi-han', 'c1-lhopital',
        "Quy tắc L'Hôpital",
        r"\lim_{x\to a}\frac{f(x)}{g(x)}=\lim_{x\to a}\frac{f'(x)}{g'(x)}",
        "Với dạng vô định 0/0 hoặc ∞/∞, giới hạn của thương f/g bằng giới hạn của thương các đạo hàm f'/g' nếu giới hạn sau cùng tồn tại.",
        symbols=[
            (r'f,\ g', 'hai hàm khả vi trên lân cận bị thủng của a'),
            (r"f'(x),\ g'(x)", 'đạo hàm của tử và mẫu (lấy riêng, không phải đạo hàm thương)'),
        ],
        conditions=[
            r'Dạng vô định $\dfrac{0}{0}$ hoặc $\dfrac{\infty}{\infty}$',
            r"$f,\ g$ khả vi và $g'(x)\ne 0$ trên lân cận bị thủng của $a$",
            'Giới hạn vế phải tồn tại (hữu hạn hoặc vô cực); nếu vẫn vô định thì lặp lại',
            'Có thể quy về x → a, a⁺, a⁻, +∞ hoặc −∞',
        ],
        examples=[(
            r"Tính $\lim_{x\to 0}\dfrac{e^x-1-x}{x^2}$.",
            [
                r"Thay $x=0$: tử $=e^0-0-1=0$, mẫu $=0$ → dạng $\dfrac{0}{0}$, dùng L'Hôpital.",
                r"Áp dụng lần 1: $\lim_{x\to 0}\dfrac{e^x-1}{2x}$ — vẫn là $\dfrac{0}{0}$.",
                r"Áp dụng lần 2: $\lim_{x\to 0}\dfrac{e^x}{2}=\dfrac{1}{2}$.",
                r"Vậy $\lim_{x\to 0}\dfrac{e^x-1-x}{x^2}=\dfrac{1}{2}$.",
            ],
            r'\frac{1}{2}',
        )],
        tags=["L'Hôpital", 'lhopital', 'vô định', '0/0', '∞/∞', 'giới hạn hàm số'],
    ),
    F(
        'gioi-han-dang-1-vo-cung', 'c1-gioi-han', 'c1-lhopital',
        'Giới hạn dạng 1^∞ (dùng số e)',
        r'\lim_{x\to a} u(x)^{v(x)}=\exp\!\left(\lim_{x\to a} v(x)\bigl(u(x)-1\bigr)\right)\qquad (u\to 1,\ v\to\infty)',
        'Khi biểu thức có dạng 1 mũ vô cùng, lấy lôgarit để đưa về dạng 0·∞ rồi dùng công thức mũ với giới hạn v·(u − 1).',
        symbols=[
            (r'u(x)', 'hàm cơ số tiến tới 1'),
            (r'v(x)', 'số mũ tiến tới vô cực'),
        ],
        conditions=[
            r'$u(x)\to 1$ và $v(x)\to\infty$ (hoặc $-\infty$)',
            r'Hoặc viết lại $u^v=e^{v\ln u}$ rồi dùng $\ln u\sim u-1$',
        ],
        examples=[(
            r'Tính $\lim_{x\to\infty}\left(1+\dfrac{2}{x}\right)^x$.',
            [
                r'Dạng $1^\infty$ với $u=1+\dfrac{2}{x}$, $v=x$.',
                r'Ta có $v(u-1)=x\cdot\dfrac{2}{x}=2$.',
                r'Vậy giới hạn $=e^{2}$.',
            ],
            r'e^{2}',
        )],
        tags=['1 vô cùng', 'số e', 'vô định', 'giới hạn hàm số'],
    ),
    F(
        'ham-so-lien-tuc', 'c1-gioi-han', 'c1-lien-tuc',
        'Hàm số liên tục tại một điểm',
        r'\lim_{x\to a}f(x)=f(a)',
        'Hàm số liên tục tại a nếu giới hạn của f khi x tiến tới a tồn tại và đúng bằng giá trị của hàm tại a.',
        symbols=[
            (r'a', 'điểm đang xét, thuộc tập xác định của f'),
        ],
        conditions=[
            r'$f$ xác định tại $a$',
            r'$\lim_{x\to a}f(x)$ tồn tại (hai giới hạn một phía bằng nhau)',
            r'Giới hạn đó bằng $f(a)$',
        ],
        examples=[(
            r'Cho $f(x)=\dfrac{x^2-1}{x-1}$ với $x\ne 1$ và $f(1)=m$. Tìm $m$ để $f$ liên tục tại $1$.',
            [
                r'Với $x\ne 1$: $f(x)=\dfrac{(x-1)(x+1)}{x-1}=x+1$.',
                r'$\lim_{x\to 1}f(x)=\lim_{x\to 1}(x+1)=2$.',
                r'Để liên tục tại $1$ cần $f(1)=\lim_{x\to 1}f(x)$, tức $m=2$.',
            ],
            r'm=2',
        )],
        tags=['liên tục', 'hàm số', 'gián đoạn'],
    ),
    F(
        'phan-loai-diem-gian-doan', 'c1-gioi-han', 'c1-lien-tuc',
        'Phân loại điểm gián đoạn',
        r'L_1=\lim_{x\to a^-}f(x),\qquad L_2=\lim_{x\to a^+}f(x)',
        'Điểm gián đoạn loại 1 khi hai giới hạn một phía đều hữu hạn (bỏ được nếu L₁ = L₂, nhảy nếu L₁ ≠ L₂). Loại 2 khi ít nhất một giới hạn một phía bằng vô cực hoặc không tồn tại.',
        symbols=[
            (r'L_1', 'giới hạn bên trái tại a'),
            (r'L_2', 'giới hạn bên phải tại a'),
        ],
        conditions=[
            r'Loại 1 – bỏ được: $L_1=L_2$ hữu hạn nhưng $f(a)$ không xác định hoặc $\ne L_1$',
            r'Loại 1 – nhảy: $L_1\ne L_2$ và cả hai hữu hạn',
            r'Loại 2: một phía bằng $\pm\infty$ hoặc dao động không có giới hạn (vd. $\sin(1/x)$)',
        ],
        examples=[(
            r'Phân loại điểm gián đoạn của $f(x)=\dfrac{1}{x}$ tại $x=0$ và của $f(x)=\dfrac{\sin x}{x}$ tại $x=0$ (với $f(0)=1$).',
            [
                r'Với $g(x)=\dfrac{1}{x}$: $\lim_{x\to 0^+}g(x)=+\infty$, $\lim_{x\to 0^-}g(x)=-\infty$ → gián đoạn loại 2.',
                r'Với $f(x)=\dfrac{\sin x}{x}$: $\lim_{x\to 0}f(x)=1=f(0)$ → thực ra liên tục tại $0$.',
                r'Nếu không định nghĩa $f(0)=1$ thì đó là gián đoạn loại 1 bỏ được.',
            ],
            r'1/x: loại 2; sin x/x: bỏ được',
        )],
        tags=['gián đoạn', 'phân loại', 'liên tục'],
    ),
    F(
        'dinh-ly-bolzano-weierstrass', 'c1-gioi-han', 'c1-lien-tuc',
        'Định lý Bolzano–Cauchy & Weierstrass',
        r'f\in C[a,b],\ f(a)f(b)<0\ \Rightarrow\ \exists c\in(a,b):\ f(c)=0',
        'Hàm liên tục trên đoạn [a, b] nhận mọi giá trị trung gian giữa f(a) và f(b). Đặc biệt, nếu f(a) và f(b) trái dấu thì phương trình f(x) = 0 có ít nhất một nghiệm trong (a, b). Hàm liên tục trên đoạn đóng còn đạt giá trị lớn nhất và nhỏ nhất.',
        symbols=[
            (r'C[a,b]', 'tập các hàm liên tục trên đoạn [a, b]'),
            (r'c', 'điểm nghiệm trung gian'),
        ],
        conditions=[
            r'$f$ liên tục trên toàn bộ đoạn $[a,b]$',
            r'$f(a)$ và $f(b)$ trái dấu (cho kết luận có nghiệm)',
        ],
        examples=[(
            r'Chứng minh phương trình $x^3+x-1=0$ có ít nhất một nghiệm trong $(0,1)$.',
            [
                r'Xét $f(x)=x^3+x-1$, là hàm đa thức nên liên tục trên $[0,1]$.',
                r'$f(0)=-1<0$ và $f(1)=1+1-1=1>0$.',
                r'Vì $f(0)f(1)<0$, định lý Bolzano–Cauchy cho $c\in(0,1)$ với $f(c)=0$.',
            ],
            r'x\in(0,1):\ x^3+x-1=0',
        )],
        tags=['Bolzano', 'giá trị trung gian', 'Weierstrass', 'liên tục', 'nghiệm'],
    ),
]
# ---------------------------------------------------------------- CHƯƠNG 2
SEED_FORMULAS += [
    F(
        'dinh-nghia-dao-ham', 'c2-dao-ham', 'c2-dinh-nghia',
        'Định nghĩa đạo hàm tại một điểm',
        r"f'(x_0)=\lim_{\Delta x\to 0}\frac{f(x_0+\Delta x)-f(x_0)}{\Delta x}=\lim_{x\to x_0}\frac{f(x)-f(x_0)}{x-x_0}",
        'Đạo hàm của f tại x₀ là giới hạn của tỉ số biến thiên (số gia hàm chia số gia đối số) khi số gia đối số tiến tới 0.',
        symbols=[
            (r'x_0', 'điểm lấy đạo hàm'),
            (r'\Delta x', 'số gia của biến, tiến tới 0'),
            (r'\Delta y=f(x_0+\Delta x)-f(x_0)', 'số gia của hàm số'),
            (r"f'(x_0)", 'đạo hàm tại x₀ (hệ số góc tiếp tuyến)'),
        ],
        conditions=[
            r'$f$ xác định trên một lân cận của $x_0$',
            'Giới hạn tỉ số tồn tại hữu hạn (khi đó f khả vi tại x₀)',
        ],
        examples=[(
            r"Tính $f'(2)$ với $f(x)=x^2$ theo định nghĩa.",
            [
                r"$f'(2)=\lim_{x\to 2}\dfrac{x^2-4}{x-2}=\lim_{x\to 2}\dfrac{(x-2)(x+2)}{x-2}$.",
                r"Rút gọn: $\lim_{x\to 2}(x+2)=4$.",
                r"Vậy $f'(2)=4$.",
            ],
            r'4',
        )],
        tags=['định nghĩa', 'đạo hàm', 'tỉ số biến thiên'],
    ),
    F(
        'quy-tac-tich-thuong', 'c2-dao-ham', 'c2-dinh-nghia',
        'Quy tắc tích, thương và hàm hợp (chain rule)',
        r"(uv)'=u'v+uv',\qquad \left(\frac{u}{v}\right)'=\frac{u'v-uv'}{v^2},\qquad \bigl(f(g(x))\bigr)'=f'(g(x))\cdot g'(x)",
        'Ba quy tắc cơ bản để lấy đạo hàm của tích, thương và hàm hợp nhiều lớp.',
        symbols=[
            (r'u,\ v', 'các hàm khả vi của x'),
            (r'g(x)', 'hàm bên trong; đạo hàm nhân thêm $g\'(x)$ theo quy tắc dây xích'),
        ],
        conditions=[
            r'$u,v$ khả vi; với thương cần $v\ne 0$',
            'Hàm hợp f∘g khả vi khi g khả vi tại x và f khả vi tại g(x)',
        ],
        examples=[(
            r"Tính đạo hàm của $y=(x^2+1)\sin x$.",
            [
                r"Đặt $u=x^2+1\Rightarrow u'=2x$; $v=\sin x\Rightarrow v'=\cos x$.",
                r"$y'=u'v+uv'=2x\sin x+(x^2+1)\cos x$.",
                r"Kết quả: $y'=2x\sin x+(x^2+1)\cos x$.",
            ],
            r"2x\sin x+(x^2+1)\cos x",
        )],
        tags=['quy tắc', 'tích', 'thương', 'hàm hợp', 'chain rule'],
    ),
    F(
        'dao-ham-ham-an-nguoc', 'c2-dao-ham', 'c2-dinh-nghia',
        'Đạo hàm hàm ẩn & hàm ngược',
        r"\frac{dy}{dx}=-\frac{F_x(x,y)}{F_y(x,y)},\qquad \bigl(f^{-1}\bigr)'(y)=\frac{1}{f'(x)},\quad y=f(x)",
        'Với phương trình ẩn F(x, y) = 0, lấy đạo hàm hai vế theo x rồi giải ra y′ (hoặc dùng công thức F_x, F_y). Với hàm ngược, đạo hàm bằng nghịch đảo đạo hàm tại điểm tương ứng.',
        symbols=[
            (r'F_x,\ F_y', 'đạo hàm riêng của F theo x và theo y'),
            (r'f^{-1}', 'hàm ngược của f'),
        ],
        conditions=[
            r'$F_y\ne 0$ (định lý hàm ẩn)',
            r"$f'(x)\ne 0$ để hàm ngược khả vi tại $y=f(x)$",
        ],
        examples=[(
            r"Cho $x^2+y^2=25$. Tính $y'$ tại điểm $(3,4)$.",
            [
                r"Lấy đạo hàm hai vế theo $x$: $2x+2y\,y'=0$.",
                r"Suy ra $y'=-\dfrac{x}{y}$.",
                r"Tại $(3,4)$: $y'=-\dfrac{3}{4}$.",
            ],
            r"-\frac{3}{4}",
        )],
        tags=['hàm ẩn', 'hàm ngược', 'đạo hàm', 'vi phân'],
    ),
    F(
        'bang-dao-ham-co-ban', 'c2-dao-ham', 'c2-co-ban',
        'Bảng đạo hàm các hàm sơ cấp',
        r"(x^\alpha)'=\alpha x^{\alpha-1},\ \ (e^x)'=e^x,\ \ (a^x)'=a^x\ln a,\ \ (\ln x)'=\frac{1}{x},\ \ (\sin x)'=\cos x,\ \ (\cos x)'=-\sin x",
        'Các công thức đạo hàm nền tảng của luỹ thừa, hàm mũ, logarit và hàm lượng giác dùng thường xuyên.',
        symbols=[
            (r'\alpha', 'số mũ thực'),
            (r'a', r'cơ số hàm mũ, $a>0,\ a\ne 1$'),
        ],
        conditions=[
            r'$x>0$ với $x^\alpha$ và $\ln x$ tổng quát',
            r'Góc $x$ đo bằng radian',
        ],
        examples=[(
            r"Tính đạo hàm của $f(x)=x^3\ln x$.",
            [
                r"Áp dụng quy tắc tích với $u=x^3$, $v=\ln x$: $u'=3x^2$, $v'=\dfrac{1}{x}$.",
                r"$f'(x)=3x^2\ln x+x^3\cdot\dfrac{1}{x}$.",
                r"$f'(x)=3x^2\ln x+x^2=x^2(3\ln x+1)$.",
            ],
            r"x^2(3\ln x+1)",
        )],
        tags=['bảng đạo hàm', 'sơ cấp', 'luỹ thừa', 'lượng giác', 'logarit'],
    ),
    F(
        'dao-ham-luong-giac-mo-rong', 'c2-dao-ham', 'c2-co-ban',
        'Đạo hàm tan, cot và hàm lượng giác ngược',
        r"(\tan x)'=\frac{1}{\cos^2 x}=1+\tan^2x,\qquad (\arcsin x)'=\frac{1}{\sqrt{1-x^2}},\qquad (\arctan x)'=\frac{1}{1+x^2}",
        'Đạo hàm của tan, cot, arcsin, arccos, arctan — các công thức bổ sung cho bảng đạo hàm cơ bản.',
        symbols=[
            (r'\arcsin x,\ \arctan x', 'hàm lượng giác ngược, $|x|<1$ với arcsin'),
        ],
        conditions=[
            r'$\tan x,\cot x$ xác định (mẫu khác 0)',
            r'$\arcsin x$: $-1<x<1$; $\arctan x$: mọi $x\in\mathbb{R}$',
        ],
        examples=[(
            r"Tính đạo hàm của $y=\arctan(2x)$.",
            [
                r"Đặt $u=2x$, $u'=2$.",
                r"$y'=\dfrac{1}{1+u^2}\cdot u'=\dfrac{2}{1+4x^2}$.",
            ],
            r"\frac{2}{1+4x^2}",
        )],
        tags=['đạo hàm', 'lượng giác', 'lượng giác ngược', 'arctan', 'arcsin'],
    ),
    F(
        'dao-ham-cap-cao-leibniz', 'c2-dao-ham', 'c2-cap-cao',
        'Đạo hàm cấp cao & công thức Leibniz',
        r"(uv)^{(n)}=\sum_{k=0}^{n}\binom{n}{k}u^{(k)}v^{(n-k)}",
        'Đạo hàm cấp n của tích hai hàm được tính theo công thức Leibniz, tương tự nhị thức Newton.',
        symbols=[
            (r'u^{(k)}', 'đạo hàm cấp k của u (với $u^{(0)}=u$)'),
            (r'\binom{n}{k}', 'tổ hợp chập k của n'),
        ],
        conditions=['u, v khả vi đến cấp n trong lân cận đang xét'],
        examples=[(
            r"Tính đạo hàm cấp 2 của $y=x e^x$.",
            [
                r"$y'=e^x+x e^x=(x+1)e^x$.",
                r"$y''=e^x+(x+1)e^x=(x+2)e^x$.",
                r"Hoặc dùng Leibniz: $y''=x''e^x+2x'(e^x)'+x(e^x)''=0+2e^x+xe^x=(x+2)e^x$.",
            ],
            r"(x+2)e^x",
        )],
        tags=['đạo hàm cấp cao', 'Leibniz', 'cấp hai'],
    ),
    F(
        'vi-phan-toan-phan-1bien', 'c2-dao-ham', 'c2-cap-cao',
        'Vi phân & xấp xỉ tuyến tính',
        r"df=f'(x)\,dx,\qquad f(x_0+\Delta x)\approx f(x_0)+f'(x_0)\,\Delta x",
        'Vi phân của f là f′(x) nhân với vi phân dx của biến. Công thức xấp xỉ tuyến tính dùng để tính gần đúng giá trị hàm gần x₀.',
        symbols=[
            (r'dx', 'vi phân của biến độc lập (số gia nhỏ)'),
            (r'df', 'vi phân của hàm số'),
            (r'\Delta x', 'số gia thực tế của đối số'),
        ],
        conditions=[
            r'$f$ khả vi tại $x_0$',
            r'$\Delta x$ đủ nhỏ thì sai số $o(\Delta x)$ không đáng kể',
        ],
        examples=[(
            r"Tính gần đúng $\sqrt{4.02}$.",
            [
                r"Chọn $f(x)=\sqrt{x}$, $x_0=4$, $\Delta x=0{,}02$.",
                r"$f(4)=2$, $f'(x)=\dfrac{1}{2\sqrt{x}}\Rightarrow f'(4)=\dfrac{1}{4}$.",
                r"$\sqrt{4{,}02}\approx 2+\dfrac{1}{4}\cdot 0{,}02=2{,}005$.",
            ],
            r'2{,}005',
        )],
        tags=['vi phân', 'xấp xỉ', 'tuyến tính', 'tính gần đúng'],
    ),
    F(
        'dinh-ly-rolle', 'c2-dao-ham', 'c2-trung-binh',
        'Định lý Rolle',
        r"f\in C[a,b],\ f\in D(a,b),\ f(a)=f(b)\ \Rightarrow\ \exists c\in(a,b):\ f'(c)=0",
        'Nếu hàm liên tục trên [a, b], khả vi trên (a, b) và hai đầu mút bằng nhau thì có ít nhất một điểm trong (a, b) mà đạo hàm bằng 0 (tiếp tuyến nằm ngang).',
        symbols=[
            (r'c', 'điểm tới hạn trong khoảng mở (a, b)'),
            (r'C[a,b]', 'hàm liên tục trên đoạn [a, b]'),
        ],
        conditions=[
            r'Liên tục trên đoạn đóng $[a,b]$',
            r'Khả vi trên khoảng mở $(a,b)$',
            r'$f(a)=f(b)$',
        ],
        examples=[(
            r"Kiểm tra định lý Rolle cho $f(x)=x^2-4x+3$ trên $[1,3]$.",
            [
                r"$f$ là đa thức nên liên tục trên $[1,3]$, khả vi trên $(1,3)$.",
                r"$f(1)=0$, $f(3)=0$ nên $f(1)=f(3)$.",
                r"$f'(x)=2x-4=0\Rightarrow x=2\in(1,3)$. Vậy $c=2$.",
            ],
            r'c=2',
        )],
        tags=['Rolle', 'định lý', 'giá trị trung bình', 'cực trị'],
    ),
    F(
        'dinh-ly-lagrange', 'c2-dao-ham', 'c2-trung-binh',
        'Định lý Lagrange (giá trị trung bình)',
        r"f(b)-f(a)=f'(c)(b-a),\qquad c\in(a,b)",
        'Trên một khoảng, tỉ số biến thiên trung bình bằng đạo hàm tại một điểm trung gian nào đó — hệ số góc của dây cung bằng hệ số góc của tiếp tuyến song song.',
        symbols=[
            (r'c', 'điểm trung gian $a<c<b$'),
            (r'\dfrac{f(b)-f(a)}{b-a}', 'tốc độ biến thiên trung bình trên $[a,b]$'),
        ],
        conditions=[
            r'$f$ liên tục trên $[a,b]$ và khả vi trên $(a,b)$',
            r"Công thức tương đương $f'(c)=\dfrac{f(b)-f(a)}{b-a}$",
        ],
        examples=[(
            r"Áp dụng định lý Lagrange cho $f(x)=\sqrt{x}$ trên $[0,4]$.",
            [
                r"$f$ liên tục trên $[0,4]$, khả vi trên $(0,4)$.",
                r"$\dfrac{f(4)-f(0)}{4-0}=\dfrac{2-0}{4}=\dfrac{1}{2}$.",
                r"$f'(c)=\dfrac{1}{2\sqrt{c}}=\dfrac{1}{2}\Rightarrow \sqrt{c}=1\Rightarrow c=1\in(0,4)$.",
            ],
            r'c=1',
        )],
        tags=['Lagrange', 'giá trị trung bình', 'định lý', 'đạo hàm'],
    ),
    F(
        'ung-dung-cuc-tri-dao-ham', 'c2-dao-ham', 'c2-ung-dung',
        'Cực trị & dấu đạo hàm bậc hai',
        r"f'(x_0)=0,\qquad f''(x_0)>0\Rightarrow \text{min},\qquad f''(x_0)<0\Rightarrow \text{max}",
        'Điểm tới hạn là nơi đạo hàm bằng 0 hoặc không tồn tại. Dấu của đạo hàm bậc hai tại điểm tới hạn cho biết đó là cực tiểu (lõm lên) hay cực đại (lõm xuống).',
        symbols=[
            (r'x_0', 'điểm tới hạn, $f\'(x_0)=0$'),
            (r"f''(x_0)", 'đạo hàm cấp hai tại $x_0$'),
        ],
        conditions=[
            r'$f$ khả vi tới cấp 2 quanh $x_0$',
            r"Nếu $f''(x_0)=0$ thì tiêu chuẩn này không kết luận, cần xét dấu $f'$ hoặc đạo hàm cấp cao hơn",
        ],
        examples=[(
            r"Tìm cực trị của $f(x)=x^3-3x$.",
            [
                r"$f'(x)=3x^2-3=3(x-1)(x+1)=0\Rightarrow x=\pm 1$.",
                r"$f''(x)=6x$: $f''(1)=6>0\Rightarrow$ cực tiểu tại $x=1$, $f(1)=-2$.",
                r"$f''(-1)=-6<0\Rightarrow$ cực đại tại $x=-1$, $f(-1)=2$.",
            ],
            r"CT: (1,-2);\ CĐ: (-1,2)",
        )],
        tags=['cực trị', 'cực đại', 'cực tiểu', 'ứng dụng', 'đạo hàm'],
    ),
    F(
        'dao-ham-logarit', 'c2-dao-ham', 'c2-ung-dung',
        'Đạo hàm lôgarit (logarithmic differentiation)',
        r"y=f(x)^{g(x)}\ \Rightarrow\ \frac{y'}{y}=g'(x)\ln f(x)+g(x)\frac{f'(x)}{f(x)}",
        'Với hàm có dạng luỹ thừa phụ thuộc biến (u^v), lấy ln hai vế rồi đạo hàm ẩn để đưa về tổng đạo hàm đơn giản.',
        symbols=[
            (r'f(x)', 'cơ số phụ thuộc x, $f(x)>0$'),
            (r'g(x)', 'số mũ phụ thuộc x'),
        ],
        conditions=[
            r'$f(x)>0$ trên khoảng đang xét để $\ln f(x)$ xác định',
            r'$f,g$ khả vi',
        ],
        examples=[(
            r"Tính đạo hàm của $y=x^x$ với $x>0$.",
            [
                r"Lấy $\ln$: $\ln y=x\ln x$.",
                r"Đạo hàm hai vế: $\dfrac{y'}{y}=\ln x+1$.",
                r"$y'=x^x(\ln x+1)$.",
            ],
            r"x^x(\ln x+1)",
        )],
        tags=['logarit', 'luỹ thừa', 'đạo hàm', 'x^x'],
    ),
]
# ---------------------------------------------------------------- CHƯƠNG 3
SEED_FORMULAS += [
    F(
        'bang-nguyen-ham-co-ban', 'c3-tich-phan', 'c3-nguyen-ham',
        'Bảng nguyên hàm cơ bản',
        r'\int x^\alpha\,dx=\frac{x^{\alpha+1}}{\alpha+1}+C\ (\alpha\ne-1),\quad \int\frac{dx}{x}=\ln|x|+C,\quad \int e^x\,dx=e^x+C,\quad \int \cos x\,dx=\sin x+C',
        'Các nguyên hàm nền tảng của luỹ thừa, phân thức, hàm mũ và lượng giác — nền tảng để tính mọi tích phân.',
        symbols=[
            (r'C', 'hằng số tích phân tuỳ ý'),
            (r'\alpha', 'số mũ thực khác −1'),
        ],
        conditions=[
            r'$\alpha\ne -1$ trong công thức luỹ thừa',
            r'$\ln|x|$ dùng giá trị tuyệt đối để xác định cả khi $x<0$',
            r'Mỗi nguyên hàm sai khác nhau hằng số $C$',
        ],
        examples=[(
            r"Tính $\int\left(3x^2-\dfrac{2}{x}+e^x\right)\mathrm{d}x$.",
            [
                r"Tích phân từng hạng: $\int 3x^2dx=3\cdot\dfrac{x^3}{3}=x^3$.",
                r"$\int\dfrac{2}{x}dx=2\ln|x|$; $\int e^x dx=e^x$.",
                r"Vậy kết quả $x^3-2\ln|x|+e^x+C$.",
            ],
            r"x^3-2\ln|x|+e^x+C",
        )],
        tags=['nguyên hàm', 'bảng cơ bản', 'tích phân bất định'],
    ),
    F(
        'nguyen-ham-luong-giac-mo-rong', 'c3-tich-phan', 'c3-nguyen-ham',
        'Nguyên hàm lượng giác & hạ bậc',
        r'\int\frac{dx}{\cos^2x}=\tan x+C,\qquad \int\sin^2x\,dx=\frac{x}{2}-\frac{\sin 2x}{4}+C,\qquad \int\frac{dx}{a^2+x^2}=\frac{1}{a}\arctan\frac{x}{a}+C',
        'Các nguyên hàm lượng giác thường gặp và công thức hạ bậc để tích phân bình phương sin, cos.',
        symbols=[
            (r'a', 'hằng số dương $a\ne 0$'),
            (r'\sin^2x=\dfrac{1-\cos 2x}{2}', 'công thức hạ bậc'),
        ],
        conditions=[
            r'$a\ne 0$ trong công thức arctan',
            r'Biến đổi hạ bậc trước khi tích phân $\sin^m x\cos^n x$ với m, n chẵn',
        ],
        examples=[(
            r"Tính $\int\sin^2x\,dx$.",
            [
                r"Dùng hạ bậc: $\sin^2x=\dfrac{1-\cos 2x}{2}$.",
                r"$\int\left(\dfrac{1}{2}-\dfrac{\cos 2x}{2}\right)dx=\dfrac{x}{2}-\dfrac{\sin 2x}{4}+C$.",
            ],
            r"\frac{x}{2}-\frac{\sin 2x}{4}+C",
        )],
        tags=['nguyên hàm', 'lượng giác', 'hạ bậc'],
    ),
    F(
        'tich-phan-doi-bien', 'c3-tich-phan', 'c3-phuong-phap',
        'Phương pháp đổi biến số (u-substitution)',
        r"\int f\bigl(u(x)\bigr)u'(x)\,dx=\int f(u)\,du,\qquad u=u(x)",
        'Đổi biến để đưa tích phân về dạng cơ bản: đặt u = u(x), tính du = u′(x)dx rồi thay toàn bộ biểu thức theo u.',
        symbols=[
            (r'u(x)', 'biến mới, hàm khả vi của x'),
            (r'du', 'vi phân của biến mới, $du=u\'(x)dx$'),
        ],
        conditions=[
            r'Hàm $u(x)$ khả vi liên tục trên miền tích phân',
            'Sau khi đổi biến phải thay hết x và dx theo u, du (hoặc đổi cận nếu là tích phân xác định)',
        ],
        examples=[(
            r"Tính $\int 2x\cos(x^2)\,dx$.",
            [
                r"Đặt $u=x^2\Rightarrow du=2x\,dx$.",
                r"Tích phân trở thành $\int\cos u\,du=\sin u+C$.",
                r"Thay lại $u=x^2$: $\sin(x^2)+C$.",
            ],
            r"\sin(x^2)+C",
        )],
        tags=['đổi biến', 'u-substitution', 'tích phân', 'nguyên hàm'],
    ),
    F(
        'tich-phan-tung-phan', 'c3-tich-phan', 'c3-phuong-phap',
        'Tích phân từng phần (Integration by Parts)',
        r'\int u\,dv=uv-\int v\,du',
        'Đảo chiều quy tắc đạo hàm của tích để tính tích phân của tích hai hàm, thường dùng với đa thức nhân hàm mũ hoặc lượng giác.',
        symbols=[
            (r'u', 'hàm chọn để lấy đạo hàm ($du$ đơn giản hơn)'),
            (r'dv', 'phần còn lại chọn để lấy nguyên hàm ($v$)'),
        ],
        conditions=[
            r'Chọn $u$ theo thứ tự ưu tiên: logarit, đa thức, lượng giác, hàm mũ (LIATE)',
            r'Có thể lặp lại nhiều lần, hoặc dùng vòng lặp để giải phương trình với tích phân cần tìm',
        ],
        examples=[(
            r"Tính $\int x e^x\,dx$.",
            [
                r"Đặt $u=x\Rightarrow du=dx$; $dv=e^x dx\Rightarrow v=e^x$.",
                r"$\int x e^x dx=x e^x-\int e^x dx$.",
                r"$=x e^x-e^x+C=e^x(x-1)+C$.",
            ],
            r"e^x(x-1)+C",
        )],
        tags=['tích phân từng phần', 'từng phần', 'nguyên hàm', 'IBP'],
    ),
    F(
        'tich-phan-ham-huu-ti', 'c3-tich-phan', 'c3-phuong-phap',
        'Tích phân hàm hữu tỉ (phân tích phân thức đơn giản)',
        r'\frac{P(x)}{Q(x)}=\sum\frac{A_i}{(x-a_i)^{k}}+\sum\frac{B_jx+C_j}{(x^2+px+q)^{m}}',
        'Phân tích phân thức hữu tỉ thành tổng các phân thức đơn giản rồi tích phân từng phần bằng logarit hoặc arctan.',
        symbols=[
            (r'P,Q', 'đa thức, bậc P nhỏ hơn bậc Q (nếu không thì chia đa thức trước)'),
            (r'a_i', 'nghiệm thực của mẫu'),
        ],
        conditions=[
            'Bậc tử nhỏ hơn bậc mẫu; nếu không, thực hiện phép chia đa thức',
            r'Phân tích mẫu thành nhân tử bậc 1 và bậc 2 vô nghiệm thực',
        ],
        examples=[(
            r"Tính $\int\dfrac{x+1}{x^2-1}\,dx$ (với $x\ne\pm 1$).",
            [
                r"Phân tích: $\dfrac{x+1}{(x-1)(x+1)}=\dfrac{1}{x-1}$.",
                r"$\int\dfrac{dx}{x-1}=\ln|x-1|+C$.",
            ],
            r"\ln|x-1|+C",
        )],
        tags=['hữu tỉ', 'phân thức', 'tích phân', 'đồng nhất hệ số'],
    ),
    F(
        'dinh-nghia-tich-phan-xac-dinh', 'c3-tich-phan', 'c3-xac-dinh',
        'Định nghĩa tích phân xác định (Riemann)',
        r'\int_a^b f(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^{n}f(x_i)\Delta x,\qquad \Delta x=\frac{b-a}{n}',
        'Tích phân xác định là giới hạn của tổng Riemann khi chia đoạn [a, b] thành n phần đều và cho n tiến tới vô cực.',
        symbols=[
            (r'\Delta x', 'độ dài mỗi đoạn nhỏ $(b-a)/n$'),
            (r'x_i', 'điểm lấy mẫu trong đoạn thứ i'),
            (r'[a,b]', 'đoạn lấy tích phân'),
        ],
        conditions=[
            r'$f$ liên tục (hoặc khả tích) trên $[a,b]$',
            r'$\int_a^a f=0$, $\int_a^b f=-\int_b^a f$',
        ],
        examples=[(
            r"Dùng định nghĩa tính $\int_0^1 x\,dx$.",
            [
                r"Chia $[0,1]$ thành $n$ phần, $\Delta x=\dfrac{1}{n}$, chọn $x_i=\dfrac{i}{n}$.",
                r"Tổng Riemann: $\sum_{i=1}^n \dfrac{i}{n}\cdot\dfrac{1}{n}=\dfrac{1}{n^2}\cdot\dfrac{n(n+1)}{2}$.",
                r"Cho $n\to\infty$: $\dfrac{n(n+1)}{2n^2}\to\dfrac{1}{2}$. Vậy $\int_0^1 x\,dx=\dfrac{1}{2}$.",
            ],
            r'\frac{1}{2}',
        )],
        tags=['định nghĩa', 'Riemann', 'tích phân xác định', 'tổng tích phân'],
    ),
    F(
        'tich-phan-newton-leibniz', 'c3-tich-phan', 'c3-xac-dinh',
        'Công thức Newton–Leibniz (Định lý cơ bản)',
        r"\int_a^b f(x)\,dx=F(b)-F(a)=\Bigl[F(x)\Bigr]_a^b,\qquad F'(x)=f(x)",
        'Tích phân xác định của f trên [a, b] bằng hiệu giá trị của một nguyên hàm F tại hai đầu mút.',
        symbols=[
            (r'F', 'một nguyên hàm bất kỳ của $f$: $F\'=f$'),
            (r'[F(x)]_a^b', 'ký hiệu $F(b)-F(a)$'),
        ],
        conditions=[
            r'$f$ liên tục trên $[a,b]$',
            r'Mọi nguyên hàm $F$ đều cho cùng kết quả (hằng số $C$ triệt tiêu)',
        ],
        examples=[(
            r"Tính $\int_1^3 (2x+1)\,dx$.",
            [
                r"Nguyên hàm: $F(x)=x^2+x$.",
                r"$F(3)-F(1)=(9+3)-(1+1)=12-2=10$.",
                r"Vậy tích phân bằng $10$.",
            ],
            r'10',
        )],
        tags=['Newton-Leibniz', 'Newton', 'Leibniz', 'tích phân xác định', 'FTC'],
    ),
    F(
        'tich-phan-xac-dinh-doi-bien', 'c3-tich-phan', 'c3-xac-dinh',
        'Đổi biến & từng phần trong tích phân xác định',
        r"\int_a^b f(u(x))u'(x)\,dx=\int_{u(a)}^{u(b)}f(u)\,du,\qquad \int_a^b u\,dv=\Bigl[uv\Bigr]_a^b-\int_a^b v\,du",
        'Với tích phân xác định, khi đổi biến phải đổi cả hai cận; khi tích phân từng phần phải thay cận vào phần uv.',
        symbols=[
            (r'u(a),u(b)', 'cận mới sau khi đổi biến'),
        ],
        conditions=[
            r'Đổi cận ở đổi biến; không quên thay cận khi tính phần $uv$',
            r'Áp dụng điều kiện của từng phương pháp như tích phân bất định',
        ],
        examples=[(
            r"Tính $\int_0^1 x e^{x^2}\,dx$.",
            [
                r"Đặt $u=x^2\Rightarrow du=2x\,dx$; đổi cận $x=0\to u=0$, $x=1\to u=1$.",
                r"$\int_0^1 x e^{x^2}dx=\dfrac{1}{2}\int_0^1 e^u du$.",
                r"$=\dfrac{1}{2}\Bigl[e^u\Bigr]_0^1=\dfrac{1}{2}(e-1)$.",
            ],
            r"\frac{e-1}{2}",
        )],
        tags=['đổi biến', 'đổi cận', 'từng phần', 'tích phân xác định'],
    ),
    F(
        'dien-tich-hinh-phang', 'c3-tich-phan', 'c3-ung-dung',
        'Diện tích hình phẳng (giữa hai đường cong)',
        r'S=\int_a^b\bigl|f(x)-g(x)\bigr|\,dx',
        'Diện tích miền phẳng giới hạn bởi hai đồ thị y = f(x), y = g(x) và hai đường x = a, x = b; nếu biết đường nào nằm trên thì bỏ dấu giá trị tuyệt đối.',
        symbols=[
            (r'S', 'diện tích miền phẳng'),
            (r'f(x)-g(x)', 'khoảng cách thẳng đứng giữa hai đồ thị'),
        ],
        conditions=[
            r'Xác định hoành độ giao điểm để chia đoạn và xử lý dấu $\bigl|f-g\bigr|$',
            r'Các hàm liên tục trên $[a,b]$',
        ],
        examples=[(
            r"Tính diện tích giới hạn bởi $y=x^2$ và $y=x$ trên $[0,1]$.",
            [
                r"Trên $[0,1]$, $x\ge x^2$ nên $S=\int_0^1(x-x^2)dx$.",
                r"$=\Bigl[\dfrac{x^2}{2}-\dfrac{x^3}{3}\Bigr]_0^1=\dfrac{1}{2}-\dfrac{1}{3}$.",
                r"$S=\dfrac{1}{6}$.",
            ],
            r'\frac{1}{6}',
        )],
        tags=['diện tích', 'hình phẳng', 'ứng dụng', 'tích phân'],
    ),
    F(
        'the-tich-tron-xoay', 'c3-tich-phan', 'c3-ung-dung',
        'Thể tích vật thể tròn xoay (phương pháp đĩa)',
        r'V=\pi\int_a^b\bigl[f(x)\bigr]^2\,dx,\qquad V=\pi\int_a^b\bigl(f^2(x)-g^2(x)\bigr)\,dx',
        'Quay hình phẳng quanh trục Ox tạo vật thể tròn xoay; thiết diện vuông góc trục là hình tròn/ hình vành khăn.',
        symbols=[
            (r'V', 'thể tích vật thể tròn xoay'),
            (r'f^2-g^2', 'bán kính ngoài trừ bán kính trong (washer)'),
        ],
        conditions=[
            r'Quay quanh $Ox$; nếu quay quanh $Oy$ dùng $x=f(y)$ hoặc phương pháp vỏ trụ',
            r'$f$ liên tục, không âm trên $[a,b]$ với công thức đĩa',
        ],
        examples=[(
            r"Tính thể tích khi quay $y=\sqrt{x}$ trên $[0,4]$ quanh trục $Ox$.",
            [
                r"$V=\pi\int_0^4 (\sqrt{x})^2dx=\pi\int_0^4 x\,dx$.",
                r"$=\pi\Bigl[\dfrac{x^2}{2}\Bigr]_0^4=\pi\cdot 8$.",
                r"$V=8\pi$.",
            ],
            r'8\pi',
        )],
        tags=['thể tích', 'tròn xoay', 'ứng dụng', 'tích phân', 'đĩa'],
    ),
    F(
        'do-dai-cung', 'c3-tich-phan', 'c3-ung-dung',
        'Độ dài cung đường cong',
        r"L=\int_a^b\sqrt{1+\bigl(f'(x)\bigr)^2}\,dx,\qquad L=\int_{\alpha}^{\beta}\sqrt{\bigl(x'(t)\bigr)^2+\bigl(y'(t)\bigr)^2}\,dt",
        'Độ dài cung của đồ thị y = f(x) hoặc đường cong tham số (x(t), y(t)) được tính bằng tích phân phần tử cung ds.',
        symbols=[
            (r'ds', r'vi phân độ dài cung: $\sqrt{(dx)^2+(dy)^2}$'),
            (r'L', 'độ dài cung'),
        ],
        conditions=[
            r'$f$ khả vi liên tục trên $[a,b]$ (hàm tham số khả vi liên tục)',
        ],
        examples=[(
            r"Tính độ dài cung $y=\dfrac{2}{3}x^{3/2}$ trên $[0,3]$.",
            [
                r"$y'=\sqrt{x}\Rightarrow 1+(y')^2=1+x$.",
                r"$L=\int_0^3\sqrt{1+x}\,dx=\Bigl[\dfrac{2}{3}(1+x)^{3/2}\Bigr]_0^3$.",
                r"$=\dfrac{2}{3}(8-1)=\dfrac{14}{3}$.",
            ],
            r'\frac{14}{3}',
        )],
        tags=['độ dài cung', 'ứng dụng', 'tích phân'],
    ),
    F(
        'tich-phan-suy-rong', 'c3-tich-phan', 'c3-suy-rong',
        'Tích phân suy rộng & tiêu chuẩn p',
        r'\int_a^{+\infty}\frac{dx}{x^p}\ \text{HT}\iff p>1\ (a>0),\qquad \int_1^{+\infty}\frac{dx}{x^p}=\frac{1}{p-1}\ (p>1)',
        'Tích phân suy rộng mở rộng tích phân cho miền vô hạn hoặc hàm không bị chặn. Tích phân 1/xᵖ trên [1, +∞) hội tụ khi và chỉ khi p > 1.',
        symbols=[
            (r'p', 'số mũ của mẫu, tiêu chuẩn hội tụ'),
            (r'+\infty', 'cận vô hạn (hoặc điểm kỳ dị bên trong)'),
        ],
        conditions=[
            r'Định nghĩa: $\int_a^{+\infty}f=\lim_{b\to+\infty}\int_a^b f$',
            r'Tại điểm kỳ dị $c$: tách thành $\int_a^c+\int_c^b$ và xét giới hạn',
            r'Tiêu chuẩn so sánh dùng cho hàm không âm',
        ],
        examples=[(
            r"Khảo sát sự hội tụ của $\int_1^{+\infty}\dfrac{dx}{x^2}$.",
            [
                r"Đây là dạng $\int_1^\infty x^{-p}dx$ với $p=2>1$.",
                r"Tính trực tiếp: $\lim_{b\to\infty}\int_1^b x^{-2}dx=\lim_{b\to\infty}\Bigl[-\dfrac{1}{x}\Bigr]_1^b$.",
                r"$=\lim_{b\to\infty}\left(1-\dfrac{1}{b}\right)=1$. Vậy hội tụ và bằng $1$.",
            ],
            r'1',
        )],
        tags=['tích phân suy rộng', 'suy rộng', 'hội tụ', 'tiêu chuẩn p'],
    ),
]
# ---------------------------------------------------------------- CHƯƠNG 4
SEED_FORMULAS += [
    F(
        'dinh-nghia-chuoi-hoi-tu', 'c4-chuoi', 'c4-chuoi-so',
        'Định nghĩa chuỗi số & điều kiện cần hội tụ',
        r'\sum_{n=1}^{\infty}a_n\ \text{HT}\iff S_N=\sum_{n=1}^{N}a_n\to S\in\mathbb{R};\qquad \text{HT}\Rightarrow a_n\to 0',
        'Chuỗi số hội tụ khi dãy tổng riêng S_N có giới hạn hữu hạn. Hệ quả: nếu chuỗi hội tụ thì số hạng tổng quát aₙ phải dần tới 0.',
        symbols=[
            (r'a_n', 'số hạng tổng quát thứ n'),
            (r'S_N', 'tổng riêng thứ N của chuỗi'),
            (r'\text{HT}', 'hội tụ (converges)'),
        ],
        conditions=[
            r'$a_n\to 0$ chỉ là điều kiện cần (không đủ): phản ví dụ chuỗi điều hoà $\sum 1/n$ phân kỳ',
            r'Nếu $a_n\not\to 0$ thì chuỗi phân kỳ ngay',
        ],
        examples=[(
            r"Xét sự hội tụ của $\sum_{n=1}^{\infty}\dfrac{n}{n+1}$.",
            [
                r"Ta có $a_n=\dfrac{n}{n+1}\to 1$ khi $n\to\infty$.",
                r"Vì $a_n\not\to 0$, điều kiện cần bị vi phạm.",
                r"Kết luận: chuỗi phân kỳ.",
            ],
            r'Phân kỳ',
        )],
        tags=['chuỗi số', 'định nghĩa', 'hội tụ', 'phân kỳ', 'điều kiện cần'],
    ),
    F(
        'chuoi-hinh-hoc', 'c4-chuoi', 'c4-chuoi-so',
        'Chuỗi hình học (geometric series)',
        r'\sum_{n=0}^{\infty}q^n=\frac{1}{1-q}\quad (|q|<1),\qquad \sum_{n=0}^{\infty}q^n\ \text{PK}\ (|q|\ge 1)',
        'Chuỗi cấp số nhân với công bội q hội tụ khi và chỉ khi |q| < 1, và khi đó tổng bằng 1/(1 − q).',
        symbols=[
            (r'q', 'công bội của cấp số nhân'),
            (r'\text{PK}', 'phân kỳ (diverges)'),
        ],
        conditions=[
            r'$|q|<1$: hội tụ; $|q|\ge 1$: phân kỳ',
            r'Công thức tổng quát hơn: $\sum_{n=0}^\infty a q^n=\dfrac{a}{1-q}$ với $|q|<1$',
        ],
        examples=[(
            r"Tính tổng $S=\sum_{n=0}^{\infty}\left(\dfrac{2}{3}\right)^n$.",
            [
                r"Đây là chuỗi hình học với $q=\dfrac{2}{3}$, $a=1$.",
                r"Vì $|q|=\dfrac{2}{3}<1$ nên hội tụ.",
                r"$S=\dfrac{1}{1-\tfrac{2}{3}}=3$.",
            ],
            r'3',
        )],
        tags=['chuỗi hình học', 'geometric', 'cấp số nhân', 'hội tụ', 'tổng chuỗi'],
    ),
    F(
        'chuoi-p-va-dieu-hoa', 'c4-chuoi', 'c4-chuoi-so',
        'Chuỗi p & chuỗi điều hoà',
        r'\sum_{n=1}^{\infty}\frac{1}{n^p}\ \text{HT}\iff p>1,\qquad \sum_{n=1}^{\infty}\frac{1}{n}\ \text{PK}',
        'Chuỗi p hội tụ khi p > 1 và phân kỳ khi p ≤ 1; chuỗi điều hoà (p = 1) phân kỳ rất chậm về +∞.',
        symbols=[
            (r'p', 'số mũ dương'),
        ],
        conditions=[
            r'$p>1$: hội tụ; $0<p\le 1$: phân kỳ',
            'Thường dùng làm chuỗi chuẩn để so sánh',
        ],
        examples=[(
            r"Xét sự hội tụ của $\sum_{n=1}^{\infty}\dfrac{1}{n^{3/2}}$.",
            [
                r"Đây là chuỗi p với $p=\dfrac{3}{2}$.",
                r"Vì $p=\dfrac{3}{2}>1$ nên chuỗi hội tụ.",
            ],
            r'Hội tụ',
        )],
        tags=['chuỗi p', 'p-series', 'chuỗi điều hòa', 'hội tụ', 'phân kỳ'],
    ),
    F(
        'tieu-chuan-so-sanh', 'c4-chuoi', 'c4-tieu-chuan',
        'Tiêu chuẩn so sánh & so sánh giới hạn',
        r'0\le a_n\le b_n,\ \sum b_n\ \text{HT}\Rightarrow\sum a_n\ \text{HT};\qquad 0<\lim_{n\to\infty}\frac{a_n}{b_n}=c<\infty\Rightarrow\sum a_n\ \text{HT}\iff\sum b_n\ \text{HT}',
        'Với chuỗi dương, so sánh trực tiếp hoặc dùng giới hạn tỉ số: nếu tỉ số tiến tới một hằng số dương hữu hạn thì hai chuỗi cùng hội tụ hoặc cùng phân kỳ.',
        symbols=[
            (r'a_n,\ b_n', 'các số hạng dương'),
            (r'c', 'giới hạn tỉ số dương hữu hạn'),
        ],
        conditions=[
            r'Các chuỗi xét phải có số hạng không âm (dương)',
            r'Với so sánh giới hạn, nếu $c=0$ và $\sum b_n$ HT thì $\sum a_n$ HT; nếu $c=\infty$ và $\sum b_n$ PK thì $\sum a_n$ PK',
        ],
        examples=[(
            r"Xét sự hội tụ của $\sum_{n=1}^{\infty}\dfrac{1}{n^2+1}$.",
            [
                r"So sánh với $\sum\dfrac{1}{n^2}$: có $\dfrac{1}{n^2+1}<\dfrac{1}{n^2}$.",
                r"Chuỗi $\sum\dfrac{1}{n^2}$ hội tụ ($p=2>1$).",
                r"Theo tiêu chuẩn so sánh, $\sum\dfrac{1}{n^2+1}$ hội tụ.",
            ],
            r'Hội tụ',
        )],
        tags=['so sánh', 'tiêu chuẩn', 'chuỗi dương', 'hội tụ'],
    ),
    F(
        'tieu-chuan-dalembert', 'c4-chuoi', 'c4-tieu-chuan',
        "Tiêu chuẩn D'Alembert (tỉ số)",
        r'\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=L:\quad L<1\Rightarrow\text{HT},\quad L>1\Rightarrow\text{PK}',
        "Với chuỗi dương, nếu giới hạn tỉ số hai số hạng liên tiếp nhỏ hơn 1 thì chuỗi hội tụ, lớn hơn 1 thì phân kỳ; bằng 1 thì tiêu chuẩn không kết luận.",
        symbols=[
            (r'L', 'giới hạn của tỉ số $a_{n+1}/a_n$'),
        ],
        conditions=[
            r'$a_n>0$ (hoặc xét $|a_n|$ với chuỗi có dấu bất kỳ)',
            r'$L=1$: không kết luận, cần tiêu chuẩn khác (so sánh, tích phân, Raabe...)',
            r'Rất hiệu quả khi $a_n$ chứa giai thừa, luỹ thừa, $n^n$',
        ],
        examples=[(
            r"Xét sự hội tụ của $\sum_{n=1}^{\infty}\dfrac{2^n}{n!}$.",
            [
                r"$a_n=\dfrac{2^n}{n!}>0$; $\dfrac{a_{n+1}}{a_n}=\dfrac{2^{n+1}}{(n+1)!}\cdot\dfrac{n!}{2^n}=\dfrac{2}{n+1}$.",
                r"$\lim_{n\to\infty}\dfrac{2}{n+1}=0<1$.",
                r"Theo tiêu chuẩn D'Alembert, chuỗi hội tụ.",
            ],
            r'Hội tụ',
        )],
        tags=["D'Alembert", 'dalembert', 'tỉ số', 'ratio test', 'tiêu chuẩn', 'giai thừa'],
    ),
    F(
        'tieu-chuan-cauchy', 'c4-chuoi', 'c4-tieu-chuan',
        'Tiêu chuẩn Cauchy (căn thức)',
        r'\lim_{n\to\infty}\sqrt[n]{a_n}=L:\quad L<1\Rightarrow\text{HT},\quad L>1\Rightarrow\text{PK}',
        'Với chuỗi dương, nếu giới hạn căn bậc n của số hạng thứ n nhỏ hơn 1 thì chuỗi hội tụ, lớn hơn 1 thì phân kỳ.',
        symbols=[
            (r'L', r'giới hạn của $\sqrt[n]{a_n}$'),
        ],
        conditions=[
            r'$a_n\ge 0$',
            r'$L=1$: không kết luận',
            r'Hiệu quả khi $a_n$ chứa luỹ thừa bậc $n$',
        ],
        examples=[(
            r"Xét sự hội tụ của $\sum_{n=1}^{\infty}\left(\dfrac{n}{2n+1}\right)^n$.",
            [
                r"$\sqrt[n]{a_n}=\dfrac{n}{2n+1}$.",
                r"$\lim_{n\to\infty}\dfrac{n}{2n+1}=\dfrac{1}{2}<1$.",
                r"Theo tiêu chuẩn Cauchy, chuỗi hội tụ.",
            ],
            r'Hội tụ',
        )],
        tags=['Cauchy', 'căn thức', 'root test', 'tiêu chuẩn', 'hội tụ'],
    ),
    F(
        'tieu-chuan-tich-phan', 'c4-chuoi', 'c4-tieu-chuan',
        'Tiêu chuẩn tích phân',
        r'\sum_{n=1}^{\infty}f(n)\ \text{HT}\iff\int_1^{+\infty}f(x)\,dx\ \text{HT}',
        'Nếu f là hàm liên tục, dương, giảm trên [1, +∞) thì chuỗi ∑f(n) hội tụ khi và chỉ khi tích phân suy rộng của f hội tụ.',
        symbols=[
            (r'f(x)', 'hàm liên tục, dương, giảm, $f(n)=a_n$'),
        ],
        conditions=[
            r'$f$ liên tục, dương và nghịch biến trên $[1,+\infty)$',
            r'Dùng để chứng minh chuỗi p và ước lượng phần dư',
        ],
        examples=[(
            r"Dùng tiêu chuẩn tích phân chứng minh $\sum_{n=1}^{\infty}\dfrac{1}{n^2}$ hội tụ.",
            [
                r"Xét $f(x)=\dfrac{1}{x^2}$: liên tục, dương, giảm trên $[1,+\infty)$.",
                r"$\int_1^{+\infty}\dfrac{dx}{x^2}=1$ hữu hạn (hội tụ).",
                r"Vậy $\sum\dfrac{1}{n^2}$ hội tụ theo tiêu chuẩn tích phân.",
            ],
            r'Hội tụ',
        )],
        tags=['tiêu chuẩn tích phân', 'integral test', 'hội tụ', 'chuỗi số'],
    ),
    F(
        'chuoi-dan-dau-leibniz', 'c4-chuoi', 'c4-tieu-chuan',
        'Chuỗi đan dấu & tiêu chuẩn Leibniz',
        r'\sum_{n=1}^{\infty}(-1)^{n-1}a_n,\quad a_n\downarrow 0\ \Rightarrow\ \text{HT}; \qquad |S-S_N|\le a_{N+1}',
        'Chuỗi đan dấu hội tụ nếu dãy giá trị tuyệt đối của các số hạng giảm dần về 0; khi đó sai số khi cắt tại N không vượt quá số hạng kế tiếp.',
        symbols=[
            (r'a_n', r'phần của số hạng không âm, $a_n\ge 0$'),
            (r'S_N', 'tổng riêng tới số hạng $N$'),
        ],
        conditions=[
            r'$a_n$ giảm đơn điệu: $a_{n+1}\le a_n$',
            r'$a_n\to 0$',
            r'Hội tụ có thể là bán hội tụ (không hội tụ tuyệt đối)',
        ],
        examples=[(
            r"Xét sự hội tụ của $\sum_{n=1}^{\infty}\dfrac{(-1)^{n-1}}{n}$.",
            [
                r"$a_n=\dfrac{1}{n}$ giảm dần và $a_n\to 0$.",
                r"Theo tiêu chuẩn Leibniz, chuỗi hội tụ.",
                r"Nhưng $\sum\dfrac{1}{n}$ phân kỳ, nên đây là hội tụ bán hội tụ (có tổng bằng $\ln 2$).",
            ],
            r'Hội tụ (bán hội tụ)',
        )],
        tags=['Leibniz', 'đan dấu', 'chuỗi xen kẽ', 'hội tụ', 'sai số'],
    ),
    F(
        'chuoi-luy-thua-ban-kinh', 'c4-chuoi', 'c4-luy-thua',
        'Chuỗi lũy thừa & bán kính hội tụ',
        r'R=\frac{1}{\limsup_{n\to\infty}\sqrt[n]{|c_n|}}=\lim_{n\to\infty}\left|\frac{c_n}{c_{n+1}}\right|,\qquad |x|<R\Rightarrow\text{HT}',
        'Chuỗi lũy thừa ∑cₙ(x − x₀)ⁿ hội tụ tuyệt đối trên khoảng (x₀ − R, x₀ + R); bán kính R tính bằng công thức Cauchy–Hadamard hoặc giới hạn tỉ số.',
        symbols=[
            (r'R', 'bán kính hội tụ'),
            (r'x_0', 'tâm của chuỗi lũy thừa'),
            (r'c_n', 'hệ số của số hạng thứ n'),
        ],
        conditions=[
            r'Miền hội tụ là một khoảng (có thể kèm đầu mút), luôn đối xứng quanh $x_0$',
            r'Kiểm tra riêng hai đầu mút $x=x_0\pm R$ để biết có lấy hay không',
        ],
        examples=[(
            r"Tìm bán kính và miền hội tụ của $\sum_{n=1}^{\infty}\dfrac{x^n}{n}$.",
            [
                r"$c_n=\dfrac{1}{n}\Rightarrow R=\lim\left|\dfrac{c_n}{c_{n+1}}\right|=\lim\dfrac{n+1}{n}=1$.",
                r"Miền hội tụ tuyệt đối: $|x|<1$, tức $(-1,1)$.",
                r"Tại $x=-1$: $\sum\dfrac{(-1)^n}{n}$ HT (Leibniz); tại $x=1$: $\sum\dfrac{1}{n}$ PK. Miền: $[-1,1)$.",
            ],
            r'R=1,\ x\in[-1,1)',
        )],
        tags=['chuỗi lũy thừa', 'bán kính hội tụ', 'miền hội tụ', 'Hadamard', 'D\'Alembert'],
    ),
    F(
        'tich-phan-dao-ham-chuoi', 'c4-chuoi', 'c4-luy-thua',
        'Đạo hàm & tích phân chuỗi lũy thừa',
        r"\left(\sum c_n(x-a)^n\right)'=\sum n c_n(x-a)^{n-1},\qquad \int\sum c_n(x-a)^n\,dx=\sum\frac{c_n(x-a)^{n+1}}{n+1}+C",
        'Trong khoảng hội tụ, chuỗi lũy thừa được lấy đạo hàm và tích phân từng số hạng; bán kính hội tụ không đổi.',
        symbols=[
            (r'c_n', 'hệ số của chuỗi'),
            (r'R', 'bán kính hội tụ giữ nguyên khi lấy đạo hàm/tích phân'),
        ],
        conditions=[
            r'Thao tác thực hiện trên khoảng mở $|x-a|<R$',
            r'Có thể dùng để tính tổng chuỗi bằng cách nhận dạng đạo hàm hoặc tích phân của chuỗi hình học',
        ],
        examples=[(
            r"Tính $\sum_{n=1}^{\infty} n x^{n-1}$ với $|x|<1$.",
            [
                r"Xuất phát từ $\sum_{n=0}^{\infty}x^n=\dfrac{1}{1-x}$.",
                r"Đạo hàm hai vế: $\sum_{n=1}^{\infty}n x^{n-1}=\dfrac{1}{(1-x)^2}$.",
            ],
            r"\frac{1}{(1-x)^2}",
        )],
        tags=['chuỗi lũy thừa', 'đạo hàm từng số hạng', 'tích phân từng số hạng', 'tổng chuỗi'],
    ),
    F(
        'cong-thuc-taylor', 'c4-chuoi', 'c4-taylor',
        'Công thức Taylor & phần dư',
        r'f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k+R_n(x),\qquad R_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1},\quad c\in(a,x)',
        'Khai triển hàm khả vi thành đa thức Taylor bậc n quanh a, kèm phần dư Lagrange biểu diễn sai số.',
        symbols=[
            (r'a', 'tâm khai triển'),
            (r'f^{(k)}(a)', 'đạo hàm cấp k tại a'),
            (r'R_n(x)', 'phần dư (sai số) bậc n'),
            (r'c', 'điểm trung gian giữa a và x'),
        ],
        conditions=[
            r'$f$ khả vi liên tục đến cấp $n+1$ trên khoảng chứa $a$ và $x$',
            r'Khi $a=0$ gọi là chuỗi Maclaurin; $R_n(x)\to 0$ thì khai triển hội tụ về $f(x)$',
        ],
        examples=[(
            r"Khai triển $f(x)=e^x$ quanh $a=0$ đến bậc 3.",
            [
                r"$f^{(k)}(x)=e^x\Rightarrow f^{(k)}(0)=1$ với mọi $k$.",
                r"$e^x=1+x+\dfrac{x^2}{2!}+\dfrac{x^3}{3!}+R_3(x)$.",
                r"Phần dư $R_3(x)=\dfrac{e^c}{4!}x^4$ với $c$ giữa $0$ và $x$.",
            ],
            r"e^x\approx 1+x+\frac{x^2}{2}+\frac{x^3}{6}",
        )],
        tags=['Taylor', 'công thức Taylor', 'phần dư', 'khai triển', 'Maclaurin'],
    ),
    F(
        'chuoi-maclaurin-co-ban', 'c4-chuoi', 'c4-taylor',
        'Chuỗi Maclaurin cơ bản cần nhớ',
        r'e^x=\sum_{n=0}^{\infty}\frac{x^n}{n!},\quad \sin x=\sum_{n=0}^{\infty}\frac{(-1)^n x^{2n+1}}{(2n+1)!},\quad \cos x=\sum_{n=0}^{\infty}\frac{(-1)^n x^{2n}}{(2n)!},\quad \frac{1}{1-x}=\sum_{n=0}^{\infty}x^n',
        'Các khai triển Maclaurin nền tảng của hàm mũ, sin, cos, chuỗi hình học, logarit và nhị thức — dùng để tính giới hạn và xấp xỉ.',
        symbols=[
            (r'n!', 'giai thừa của n'),
            (r'|x|<1', 'điều kiện hội tụ cho một số khai triển'),
        ],
        conditions=[
            r'$\ln(1+x)=\sum_{n=1}^\infty(-1)^{n-1}\dfrac{x^n}{n}$, $|x|<1$ (cả $x=1$)',
            r'$(1+x)^\alpha=\sum_{n=0}^\infty\binom{\alpha}{n}x^n$, $|x|<1$',
            r'$e^x,\ \sin x,\ \cos x$ hội tụ với mọi $x\in\mathbb{R}$',
        ],
        examples=[(
            r"Tính $\lim_{x\to 0}\dfrac{\sin x-x}{x^3}$ bằng khai triển Maclaurin.",
            [
                r"$\sin x=x-\dfrac{x^3}{6}+o(x^3)$.",
                r"Tử số: $\sin x-x=-\dfrac{x^3}{6}+o(x^3)$.",
                r"Chia cho $x^3$: $\lim_{x\to 0}\left(-\dfrac{1}{6}+\dfrac{o(x^3)}{x^3}\right)=-\dfrac{1}{6}$.",
            ],
            r'-\frac{1}{6}',
        )],
        tags=['Maclaurin', 'chuỗi Maclaurin', 'Taylor', 'khai triển', 'e^x', 'sin', 'cos'],
    ),
]
# ---------------------------------------------------------------- CHƯƠNG 5
SEED_FORMULAS += [
    F(
        'dao-ham-rieng-gradient', 'c5-ham-nhieu-bien', 'c5-dao-ham-rieng',
        'Đạo hàm riêng & Gradient',
        r'\frac{\partial f}{\partial x}=\lim_{\Delta x\to 0}\frac{f(x+\Delta x,y)-f(x,y)}{\Delta x},\qquad \nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y}\right)',
        'Đạo hàm riêng theo từng biến cho biết tốc độ biến thiên của f khi chỉ một biến thay đổi. Gradient là vector gom mọi đạo hàm riêng, chỉ hướng tăng nhanh nhất của hàm.',
        symbols=[
            (r'\partial', 'ký hiệu đạo hàm riêng'),
            (r'\nabla f', 'gradient của f (vector đạo hàm riêng)'),
            (r'\left|\nabla f\right|', 'độ lớn gradient — tốc độ tăng lớn nhất'),
        ],
        conditions=[
            r'Với hàm $n$ biến: $\nabla f=(f_{x_1},\dots,f_{x_n})$',
            r'Gradient vuông góc với đường mức/ mặt mức tại điểm đang xét',
        ],
        examples=[(
            r"Tính gradient của $f(x,y)=x^2y+e^{xy}$ tại $P(1,0)$.",
            [
                r"$f_x=2xy+y e^{xy}$; tại $(1,0)$: $f_x=0+0=0$.",
                r"$f_y=x^2+x e^{xy}$; tại $(1,0)$: $f_y=1+1=2$.",
                r"Vậy $\nabla f(1,0)=(0,2)$.",
            ],
            r'(0,2)',
        )],
        tags=['gradient', 'đạo hàm riêng', 'hàm nhiều biến', '∇'],
    ),
    F(
        'vi-phan-toan-phan', 'c5-ham-nhieu-bien', 'c5-dao-ham-rieng',
        'Vi phân toàn phần & quy tắc hàm hợp',
        r'df=f_x\,dx+f_y\,dy=\nabla f\cdot (dx,dy),\qquad \frac{dz}{dt}=f_x\frac{dx}{dt}+f_y\frac{dy}{dt}',
        'Vi phân toàn phần xấp xỉ sự thay đổi của hàm nhiều biến theo các vi phân của biến. Với hàm hợp z = f(x(t), y(t)), đạo hàm theo t là tổng các đạo hàm riêng nhân đạo hàm biến.',
        symbols=[
            (r'df', 'vi phân toàn phần của f'),
            (r'dx,\ dy', 'vi phân của các biến độc lập'),
            (r'\cdot', 'tích vô hướng của hai vector'),
        ],
        conditions=[
            r'$f$ khả vi tại điểm đang xét (có các đạo hàm riêng liên tục)',
            r'Công thức xấp xỉ: $f(x+\Delta x,y+\Delta y)\approx f(x,y)+f_x\Delta x+f_y\Delta y$',
        ],
        examples=[(
            r"Tính xấp xỉ $f(1{,}02;\,3{,}01)$ với $f(x,y)=x^y$.",
            [
                r"Tại $(1,3)$: $f=1^3=1$, $f_x=yx^{y-1}=3$, $f_y=x^y\ln x=0$.",
                r"$df\approx 3\cdot 0{,}02+0\cdot 0{,}01=0{,}06$.",
                r"$f(1{,}02;3{,}01)\approx 1+0{,}06=1{,}06$.",
            ],
            r'1{,}06',
        )],
        tags=['vi phân toàn phần', 'hàm hợp', 'xấp xỉ', 'hàm nhiều biến'],
    ),
    F(
        'dao-ham-theo-huong', 'c5-ham-nhieu-bien', 'c5-dao-ham-rieng',
        'Đạo hàm theo hướng',
        r'D_{\vec{u}}f=\nabla f\cdot\vec{u}=\left|\nabla f\right|\cos\theta,\qquad \vec{u}=(\cos\alpha,\cos\beta),\ \left|\vec{u}\right|=1',
        'Đạo hàm theo hướng u là tốc độ biến thiên của f khi đi theo hướng vector đơn vị u; bằng tích vô hướng của gradient và u.',
        symbols=[
            (r'\vec{u}', r'vector đơn vị chỉ hướng, $\left|\vec{u}\right|=1$'),
            (r'\theta', 'góc giữa gradient và hướng u'),
        ],
        conditions=[
            r'$\vec{u}$ phải là vector đơn vị (chuẩn hoá nếu cần)',
            r'$f$ khả vi tại điểm đang xét',
            r'Giá trị lớn nhất của $D_{\vec{u}}f$ là $\left|\nabla f\right|$, đạt khi $\vec{u}$ cùng hướng $\nabla f$',
        ],
        examples=[(
            r"Tính đạo hàm của $f(x,y)=x^2+3xy$ tại $(1,2)$ theo hướng $\vec{u}=(3,4)$.",
            [
                r"Chuẩn hoá: $\left|\vec{u}\right|=5\Rightarrow\vec{u}=\left(\dfrac{3}{5},\dfrac{4}{5}\right)$.",
                r"$\nabla f=(2x+3y,3x)$; tại $(1,2)$: $(8,3)$.",
                r"$D_{\vec{u}}f=8\cdot\dfrac{3}{5}+3\cdot\dfrac{4}{5}=\dfrac{36}{5}$.",
            ],
            r'\frac{36}{5}',
        )],
        tags=['đạo hàm theo hướng', 'hướng', 'gradient', 'hàm nhiều biến'],
    ),
    F(
        'hessian-cuc-tri-tu-do', 'c5-ham-nhieu-bien', 'c5-cuc-tri',
        'Cực trị tự do & tiêu chuẩn Hessian',
        r'D=\begin{vmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{vmatrix}=f_{xx}f_{yy}-f_{xy}^2',
        'Điểm dừng có f_x = f_y = 0. Xét D và f_xx: D > 0 và f_xx > 0 là cực tiểu; D > 0 và f_xx < 0 là cực đại; D < 0 là điểm yên ngựa; D = 0 cần xét thêm.',
        symbols=[
            (r'D', 'định thức Hessian (discriminant) tại điểm dừng'),
            (r'f_{xx}', 'đạo hàm riêng cấp hai theo x'),
            (r'f_{xy}', 'đạo hàm hỗn hợp'),
        ],
        conditions=[
            r'Điểm dừng: $\nabla f=0$ (hoặc đạo hàm riêng không tồn tại)',
            r'$f$ có đạo hàm riêng cấp hai liên tục ở lân cận điểm dừng',
        ],
        examples=[(
            r"Tìm cực trị của $f(x,y)=x^2+y^2-2x-4y+5$.",
            [
                r"$f_x=2x-2=0\Rightarrow x=1$; $f_y=2y-4=0\Rightarrow y=2$. Điểm dừng $(1,2)$.",
                r"$f_{xx}=2$, $f_{yy}=2$, $f_{xy}=0\Rightarrow D=4>0$.",
                r"$D>0$ và $f_{xx}=2>0\Rightarrow$ cực tiểu tại $(1,2)$, $f(1,2)=-2$.",
            ],
            r"CT:\ (1,2),\ f_{\min}=-2",
        )],
        tags=['Hessian', 'cực trị', 'hàm nhiều biến', 'điểm yên ngựa', 'cực tiểu'],
    ),
    F(
        'nhan-tu-lagrange', 'c5-ham-nhieu-bien', 'c5-cuc-tri',
        'Phương pháp nhân tử Lagrange',
        r'\nabla f=\lambda\nabla g,\qquad g(x,y)=c',
        'Tìm cực trị của f với điều kiện ràng buộc g = c bằng cách giải hệ gradient f song song với gradient g kết hợp phương trình ràng buộc.',
        symbols=[
            (r'\lambda', 'nhân tử Lagrange (số thực)'),
            (r'g(x,y)=c', 'phương trình ràng buộc'),
        ],
        conditions=[
            r'$f,\ g$ khả vi liên tục và $\nabla g\ne 0$ trên đường/mặt ràng buộc',
            r'Giải hệ $\nabla f=\lambda\nabla g$ cùng $g=c$, sau đó so sánh giá trị tại các điểm tìm được',
        ],
        examples=[(
            r"Tìm giá trị lớn nhất, nhỏ nhất của $f(x,y)=x+y$ trên đường tròn $x^2+y^2=2$.",
            [
                r"$\nabla f=(1,1)=\lambda(2x,2y)\Rightarrow 2\lambda x=1,\ 2\lambda y=1\Rightarrow x=y$.",
                r"Thay vào $x^2+y^2=2$: $2x^2=2\Rightarrow x=y=\pm 1$.",
                r"$f(1,1)=2$ (lớn nhất), $f(-1,-1)=-2$ (nhỏ nhất).",
            ],
            r"\max=2,\ \min=-2",
        )],
        tags=['Lagrange', 'nhân tử Lagrange', 'cực trị có điều kiện', 'ràng buộc'],
    ),
    F(
        'tich-phan-boi-fubini', 'c5-ham-nhieu-bien', 'c5-tich-phan-boi',
        'Tích phân bội hai & định lý Fubini',
        r'\iint_D f(x,y)\,dA=\int_a^b\left(\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\right)dx',
        'Tích phân bội hai trên miền D được tính bằng tích phân lặp: tích phân theo y trước (với cận là hàm của x), rồi theo x.',
        symbols=[
            (r'D', 'miền lấy tích phân trong mặt phẳng'),
            (r'dA=dx\,dy', 'phần tử diện tích'),
            (r'g_1,g_2', 'biên dưới và biên trên theo y của miền'),
        ],
        conditions=[
            r'$f$ liên tục trên miền đóng bị chặn $D$',
            r'Có thể đổi thứ tự tích phân nếu miền cho phép; chia miền phức tạp thành các miền đơn giản',
        ],
        examples=[(
            r"Tính $I=\iint_D xy\,dA$ với $D=\{(x,y):0\le x\le 1,\ 0\le y\le x\}$.",
            [
                r"$I=\int_0^1\left(\int_0^x xy\,dy\right)dx=\int_0^1 x\cdot\dfrac{x^2}{2}\,dx$.",
                r"$=\dfrac{1}{2}\int_0^1 x^3\,dx=\dfrac{1}{2}\cdot\dfrac{1}{4}$.",
                r"$I=\dfrac{1}{8}$.",
            ],
            r'\frac{1}{8}',
        )],
        tags=['tích phân bội', 'Fubini', 'tích phân kép', 'tích phân lặp'],
    ),
    F(
        'doi-bien-jacobian', 'c5-ham-nhieu-bien', 'c5-tich-phan-boi',
        'Đổi biến trong tích phân bội (Jacobian)',
        r'\iint_D f(x,y)\,dx\,dy=\iint_{D^{*}}f\bigl(x(u,v),y(u,v)\bigr)\left|J\right|\,du\,dv,\qquad J=\frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}x_u&x_v\\y_u&y_v\end{vmatrix}',
        'Khi đổi biến (u, v) → (x, y), phần tử diện tích được nhân với trị tuyệt đối định thức Jacobian.',
        symbols=[
            (r'J', 'định thức Jacobian của phép đổi biến'),
            (r'D^{*}', 'miền ảnh trong mặt phẳng (u, v)'),
        ],
        conditions=[
            r'Phép đổi biếnkhả vi, đơn ánh trên miền (trừ biên), $J\ne 0$ hầu khắp nơi',
            r'Phải đổi cả miền lấy tích phân sang biến mới',
        ],
        examples=[(
            r"Tính Jacobian của phép đổi biến cực $x=r\cos\varphi,\ y=r\sin\varphi$.",
            [
                r"$x_r=\cos\varphi,\ x_\varphi=-r\sin\varphi$; $y_r=\sin\varphi,\ y_\varphi=r\cos\varphi$.",
                r"$J=\cos\varphi\cdot r\cos\varphi-(-r\sin\varphi)\sin\varphi=r(\cos^2\varphi+\sin^2\varphi)=r$.",
                r"Vậy $\left|J\right|=r$, suy ra $dx\,dy=r\,dr\,d\varphi$.",
            ],
            r'J=r',
        )],
        tags=['Jacobian', 'đổi biến', 'tích phân bội', 'tọa độ cực'],
    ),
    F(
        'toa-do-cuc-tich-phan', 'c5-ham-nhieu-bien', 'c5-tich-phan-boi',
        'Tích phân trong tọa độ cực',
        r'\iint_D f(x,y)\,dx\,dy=\iint_{D^{*}}f(r\cos\varphi,r\sin\varphi)\,r\,dr\,d\varphi,\qquad x^2+y^2=r^2',
        'Với miền tròn, hình quạt hoặc biểu thức chứa x² + y², chuyển sang tọa độ cực (r, φ) giúp tích phân đơn giản hơn; nhớ nhân thêm r.',
        symbols=[
            (r'r', r'bán kính, $r\ge 0$'),
            (r'\varphi', r'góc cực, $0\le\varphi\le 2\pi$'),
            (r'r\,dr\,d\varphi', 'phần tử diện tích trong tọa độ cực'),
        ],
        conditions=[
            r'$x=r\cos\varphi,\ y=r\sin\varphi$; $dx\,dy=r\,dr\,d\varphi$',
            r'Miền tròn tâm O bán kính R: $0\le r\le R,\ 0\le\varphi\le 2\pi$',
        ],
        examples=[(
            r"Tính $I=\iint_D e^{-(x^2+y^2)}\,dx\,dy$ với $D:x^2+y^2\le 1$.",
            [
                r"Chuyển tọa độ cực: $e^{-(x^2+y^2)}=e^{-r^2}$, $dx\,dy=r\,dr\,d\varphi$.",
                r"$I=\int_0^{2\pi}\int_0^1 e^{-r^2}r\,dr\,d\varphi=2\pi\cdot\left[-\dfrac{e^{-r^2}}{2}\right]_0^1$.",
                r"$I=2\pi\cdot\dfrac{1-e^{-1}}{2}=\pi(1-e^{-1})$.",
            ],
            r'\pi(1-e^{-1})',
        )],
        tags=['tọa độ cực', 'cực', 'tích phân bội', 'đổi biến', 'Jacobian'],
    ),
    F(
        'toa-do-tru-cau', 'c5-ham-nhieu-bien', 'c5-tich-phan-boi',
        'Tọa độ trụ & tọa độ cầu (tích phân bội ba)',
        r'dV_{\text{tru}}=r\,dr\,d\varphi\,dz,\qquad dV_{\text{cau}}=\rho^2\sin\theta\,d\rho\,d\theta\,d\varphi',
        'Phần tử thể tích trong tọa độ trụ là r dr dφ dz; trong tọa độ cầu (ρ, θ, φ) là ρ² sin θ dρ dθ dφ.',
        symbols=[
            (r'\rho', r'bán kính cầu, $\rho\ge 0$'),
            (r'\theta', r'góc cực (từ trục z), $0\le\theta\le\pi$'),
            (r'\varphi', r'góc phương vị, $0\le\varphi\le 2\pi$'),
        ],
        conditions=[
            r'Trụ: $(r,\varphi,z)$ với $x=r\cos\varphi,\ y=r\sin\varphi,\ z=z$',
            r'Cầu: $x=\rho\sin\theta\cos\varphi,\ y=\rho\sin\theta\sin\varphi,\ z=\rho\cos\theta$',
        ],
        examples=[(
            r"Tính thể tích khối cầu bán kính $R$ bằng tọa độ cầu.",
            [
                r"$V=\int_0^{2\pi}\int_0^\pi\int_0^R\rho^2\sin\theta\,d\rho\,d\theta\,d\varphi$.",
                r"Tách tích phân: $2\pi\cdot\left[-\cos\theta\right]_0^\pi\cdot\dfrac{R^3}{3}$.",
                r"$=2\pi\cdot 2\cdot\dfrac{R^3}{3}=\dfrac{4\pi R^3}{3}$.",
            ],
            r'\frac{4\pi R^3}{3}',
        )],
        tags=['tọa độ trụ', 'tọa độ cầu', 'tích phân bội ba', 'thể tích'],
    ),
    F(
        'dinh-ly-green', 'c5-ham-nhieu-bien', 'c5-truong-vector',
        "Định lý Green",
        r'\oint_{\partial D}(P\,dx+Q\,dy)=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dx\,dy',
        'Tích phân đường dọc theo biên kín ∂D của một trường vector bằng tích phân bội hai của xoáy (∂Q/∂x − ∂P/∂y) trên miền D mà biên bao quanh (biên hướng dương ngược chiều kim đồng hồ).',
        symbols=[
            (r'P,\ Q', 'thành phần của trường vector $\vec{F}=(P,Q)$'),
            (r'\partial D', 'biên của miền $D$, hướng dương'),
        ],
        conditions=[
            r'$P,Q$ có đạo hàm riêng liên tục trên miền đơn liên $D$',
            r'Biên $\partial D$ định hướng dương (miền nằm bên trái khi đi dọc biên)',
        ],
        examples=[(
            r"Dùng Green tính $\oint_C(x^2-y^2)\,dx+2xy\,dy$ với $C$ là biên hình chữ nhật $[0,1]\times[0,1]$ hướng dương.",
            [
                r"$P=x^2-y^2\Rightarrow P_y=-2y$; $Q=2xy\Rightarrow Q_x=2y$.",
                r"$Q_x-P_y=2y-(-2y)=4y$.",
                r"$\iint_D 4y\,dA=\int_0^1\int_0^1 4y\,dy\,dx=\int_0^1 2\,dx=2$.",
            ],
            r'2',
        )],
        tags=['Green', 'định lý Green', 'tích phân đường', 'trường vector'],
    ),
    F(
        'dinh-ly-gauss-stokes', 'c5-ham-nhieu-bien', 'c5-truong-vector',
        'Định lý Gauss (phân kỳ) & Stokes',
        r'\oiint_S\vec{F}\cdot\vec{n}\,dS=\iiint_V\nabla\cdot\vec{F}\,dV,\qquad \oint_C\vec{F}\cdot d\vec{r}=\iint_S(\nabla\times\vec{F})\cdot\vec{n}\,dS',
        'Định lý Gauss chuyển thông lượng qua mặt kín thành tích phân bội ba của div F. Định lý Stokes chuyển lưu số dọc đường cong kín thành tích phân mặt của curl F.',
        symbols=[
            (r'\nabla\cdot\vec{F}', 'divergence (phân kỳ) của trường vector'),
            (r'\nabla\times\vec{F}', 'curl (xoáy) của trường vector'),
            (r'\vec{n}', 'vector pháp tuyến đơn vị hướng ra ngoài'),
        ],
        conditions=[
            r'$\vec{F}$ khả vi liên tục trên miền/mặt đang xét',
            r'Mặt $S$ kín (Gauss) hoặc có biên $C$ hướng dương phù hợp (Stokes)',
        ],
        examples=[(
            r"Tính thông lượng của $\vec{F}=(x,y,z)$ qua mặt cầu $S:x^2+y^2+z^2=R^2$ hướng ra ngoài.",
            [
                r"$\nabla\cdot\vec{F}=\dfrac{\partial x}{\partial x}+\dfrac{\partial y}{\partial y}+\dfrac{\partial z}{\partial z}=3$.",
                r"Theo Gauss: $\oiint_S\vec{F}\cdot\vec{n}\,dS=\iiint_V 3\,dV$.",
                r"$=3\cdot\dfrac{4\pi R^3}{3}=4\pi R^3$.",
            ],
            r'4\pi R^3',
        )],
        tags=['Gauss', 'Stokes', 'divergence', 'curl', 'trường vector', 'thông lượng'],
    ),
]
# ---------------------------------------------------------------- CHƯƠNG 6
SEED_FORMULAS += [
    F(
        'ptvp-tach-bien', 'c6-ptvp', 'c6-cap-1',
        'Phương trình vi phân tách biến',
        r'\frac{dy}{dx}=f(x)g(y)\ \Rightarrow\ \int\frac{dy}{g(y)}=\int f(x)\,dx+C',
        'Phương trình tách được hai vế: đưa mọi y sang một vế với dy, mọi x sang vế kia với dx, rồi lấy tích phân hai vế.',
        symbols=[
            (r'f(x)', 'hàm chỉ phụ thuộc x'),
            (r'g(y)', 'hàm chỉ phụ thuộc y, $g(y)\ne 0$'),
            (r'C', 'hằng số tích phân'),
        ],
        conditions=[
            r'$g(y)\ne 0$ khi chia; nếu $g(y_0)=0$ thì $y=y_0$ là nghiệm hằng cần xét riêng',
            r'Phương trình dạng $M(x)N(y)\,dx+P(x)Q(y)\,dy=0$ cũng tách biến được',
        ],
        examples=[(
            r"Giải phương trình $y'=2xy$.",
            [
                r"Tách biến: $\dfrac{dy}{y}=2x\,dx$ (với $y\ne 0$).",
                r"Tích phân hai vế: $\ln|y|=x^2+C_1$.",
                r"Suy ra $y=Ce^{x^2}$ (C tuỳ ý, kể cả $y=0$).",
            ],
            r'y=Ce^{x^2}',
        )],
        tags=['tách biến', 'PTVP cấp 1', 'vi phân', 'nghiệm tổng quát'],
    ),
    F(
        'ptvp-tuyen-tinh-cap-1', 'c6-ptvp', 'c6-cap-1',
        'PTVP tuyến tính cấp một',
        r"y'+p(x)y=q(x)\ \Rightarrow\ y=e^{-\int p\,dx}\left(\int q(x)e^{\int p\,dx}\,dx+C\right)",
        'Phương trình tuyến tính bậc nhất theo y và y′. Nhân với thừa số tích phân μ(x) = e^{∫p dx} để vế trái trở thành đạo hàm của μy.',
        symbols=[
            (r'p(x),\ q(x)', 'các hàm liên tục của x'),
            (r'\mu(x)=e^{\int p\,dx}', 'thừa số tích phân'),
        ],
        conditions=[
            r'$p,\ q$ liên tục trên khoảng đang xét',
            r'Công thức nghiệm đúng trên mọi khoảng mà $p, q$ liên tục',
        ],
        examples=[(
            r"Giải $y'+y=e^x$.",
            [
                r"$p(x)=1\Rightarrow\mu=e^{\int 1\,dx}=e^x$.",
                r"Nhân hai vế: $(e^x y)'=e^{2x}$.",
                r"$e^x y=\dfrac{1}{2}e^{2x}+C\Rightarrow y=\dfrac{1}{2}e^x+Ce^{-x}$.",
            ],
            r'y=\frac{1}{2}e^x+Ce^{-x}',
        )],
        tags=['tuyến tính cấp 1', 'thừa số tích phân', 'PTVP cấp 1', 'vi phân'],
    ),
    F(
        'ptvp-dang-cap', 'c6-ptvp', 'c6-cap-1',
        'PTVP đẳng cấp (homogeneous)',
        r"y'=f\!\left(\frac{y}{x}\right)\ \Rightarrow\ y=xu,\quad xu'=f(u)-u",
        'Phương trình đẳng cấp bậc 0: vế phải chỉ phụ thuộc tỉ số y/x. Đặt y = xu để đưa về phương trình tách biến theo u và x.',
        symbols=[
            (r'u=\dfrac{y}{x}', 'biến mới, $y=xu$'),
            (r"y'=u+xu'", 'đạo hàm theo quy tắc tích'),
        ],
        conditions=[
            r'Vế phải viết được dưới dạng hàm của $\dfrac{y}{x}$',
            r'$x\ne 0$ khi chia; xét riêng trường hợp $x=0$',
        ],
        examples=[(
            r"Giải $y'=\dfrac{y}{x}+1$ (với $x>0$).",
            [
                r"Đặt $y=xu\Rightarrow y'=u+xu'$; phương trình thành $u+xu'=u+1$.",
                r"$xu'=1\Rightarrow du=\dfrac{dx}{x}$.",
                r"$u=\ln|x|+C\Rightarrow y=x(\ln x+C)$.",
            ],
            r'y=x(\ln|x|+C)',
        )],
        tags=['đẳng cấp', 'homogeneous', 'PTVP cấp 1', 'đặt y=ux'],
    ),
    F(
        'ptvp-bernoulli', 'c6-ptvp', 'c6-cap-1',
        'Phương trình Bernoulli',
        r"y'+p(x)y=q(x)y^{\alpha}\ \Rightarrow\ z=y^{1-\alpha},\quad z'+(1-\alpha)pz=(1-\alpha)q",
        'Phương trình Bernoulli có dạng y′ + p y = q y^α. Đặt z = y^{1−α} để đưa về phương trình tuyến tính cấp một theo z.',
        symbols=[
            (r'\alpha', 'số mũ thực khác 0 và 1'),
            (r'z=y^{1-\alpha}', 'biến đổi về tuyến tính'),
        ],
        conditions=[
            r'$\alpha\ne 0,\ 1$ (nếu $\alpha=0$ hoặc $1$ là tuyến tính/tách biến)',
            r'$y>0$ khi luỹ thừa không nguyên',
        ],
        examples=[(
            r"Giải $y'+y=xy^2$.",
            [
                r"Bernoulli với $\alpha=2$: đặt $z=y^{-1}\Rightarrow z'=-y^{-2}y'$.",
                r"Chia phương trình cho $y^2$: $y^{-2}y'+y^{-1}=x\Rightarrow -z'+z=x$.",
                r"$z'-z=-x$ tuyến tính; $\mu=e^{-x}$: $(ze^{-x})'=-xe^{-x}$.",
                r"$z=x+1+Ce^x\Rightarrow y=\dfrac{1}{x+1+Ce^x}$.",
            ],
            r'y=\frac{1}{x+1+Ce^x}',
        )],
        tags=['Bernoulli', 'PTVP cấp 1', 'đổi biến', 'vi phân'],
    ),
    F(
        'ptvp-vi-phan-toan-phan', 'c6-ptvp', 'c6-cap-1',
        'PTVP vi phân toàn phần (exact)',
        r'M(x,y)\,dx+N(x,y)\,dy=0,\quad \frac{\partial M}{\partial y}=\frac{\partial N}{\partial x}\ \Rightarrow\ \exists u:\ du=M\,dx+N\,dy',
        'Nếu M dx + N dy là vi phân toàn phần của hàm u(x, y) (điều kiện ∂M/∂y = ∂N/∂x) thì nghiệm của phương trình là u(x, y) = C.',
        symbols=[
            (r'M,\ N', 'hai hàm của x, y'),
            (r'u(x,y)', r'hàm thế với $u_x=M,\ u_y=N$'),
        ],
        conditions=[
            r'$M, N$ có đạo hàm riêng liên tục trên miền đơn liên',
            r'Điều kiện exact: $\dfrac{\partial M}{\partial y}=\dfrac{\partial N}{\partial x}$',
        ],
        examples=[(
            r"Giải $(2x+y)\,dx+(x+2y)\,dy=0$.",
            [
                r"$M=2x+y\Rightarrow M_y=1$; $N=x+2y\Rightarrow N_x=1$ nên exact.",
                r"Tìm $u$: $u=\int(2x+y)dx=x^2+xy+g(y)$.",
                r"$u_y=x+g'(y)=x+2y\Rightarrow g'(y)=2y\Rightarrow g=y^2$.",
                r"Nghiệm: $x^2+xy+y^2=C$.",
            ],
            r'x^2+xy+y^2=C',
        )],
        tags=['vi phân toàn phần', 'exact', 'PTVP cấp 1', 'hàm thế'],
    ),
    F(
        'ptvp-cap-2-thuan-nhat', 'c6-ptvp', 'c6-cap-2',
        'PTVP cấp hai thuần nhất hệ số hằng',
        r"ay''+by'+cy=0\ \Rightarrow\ ar^2+br+c=0,\qquad y=C_1e^{r_1x}+C_2e^{r_2x}",
        'Với phương trình thuần nhất hệ số hằng, tìm nghiệm dạng e^{rx} rồi giải phương trình đặc trưng bậc hai; dạng nghiệm phụ thuộc dấu của biệt thức Δ.',
        symbols=[
            (r'r', 'nghiệm của phương trình đặc trưng $ar^2+br+c=0$'),
            (r'\Delta=b^2-4ac', 'biệt thức của phương trình đặc trưng'),
        ],
        conditions=[
            r'$\Delta>0$ (hai nghiệm thực phân biệt $r_1,r_2$): $y=C_1e^{r_1x}+C_2e^{r_2x}$',
            r'$\Delta=0$ (nghiệm kép $r$): $y=(C_1+C_2x)e^{rx}$',
            r'$\Delta<0$ (nghiệm phức $r=\alpha\pm\beta i$): $y=e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)$',
        ],
        examples=[(
            r"Giải $y''-3y'+2y=0$.",
            [
                r"Phương trình đặc trưng: $r^2-3r+2=0\Rightarrow r=1$ hoặc $r=2$.",
                r"Hai nghiệm thực phân biệt, $\Delta=1>0$.",
                r"Nghiệm tổng quát: $y=C_1e^{x}+C_2e^{2x}$.",
            ],
            r'y=C_1e^x+C_2e^{2x}',
        )],
        tags=['PTVP cấp 2', 'thuần nhất', 'phương trình đặc trưng', 'hệ số hằng'],
    ),
    F(
        'ptvp-cap-2-khong-thuan-nhat', 'c6-ptvp', 'c6-cap-2',
        'PTVP cấp hai không thuần nhất (nghiệm riêng)',
        r"ay''+by'+cy=f(x)\ \Rightarrow\ y=y_{tn}+y_{r},\qquad y_{tn}=C_1y_1+C_2y_2",
        'Nghiệm tổng quát = nghiệm tổng quát của phương trình thuần nhất (y_tn) cộng một nghiệm riêng y_r của phương trình không thuần nhất.',
        symbols=[
            (r'y_{tn}', 'nghiệm tổng quát của phương trình thuần nhất tương ứng'),
            (r'y_{r}', 'một nghiệm riêng nào đó của phương trình không thuần nhất'),
        ],
        conditions=[
            r'$f(x)$ có dạng đa thức, $e^{\alpha x}P(x)$, $P(x)\cos\beta x+Q(x)\sin\beta x$ hoặc tổng các dạng này → chọn $y_r$ cùng dạng',
            r'Nếu dạng $y_r$ trùng nghiệm của phương trình đặc trưng thì nhân thêm $x^s$ ($s$ là bội nghiệm)',
        ],
        examples=[(
            r"Giải $y''-y=e^{2x}$.",
            [
                r"Thuần nhất: $r^2-1=0\Rightarrow r=\pm 1$, $y_{tn}=C_1e^x+C_2e^{-x}$.",
                r"Vì $2$ không là nghiệm đặc trưng, chọn $y_r=Ae^{2x}$.",
                r"$4Ae^{2x}-Ae^{2x}=e^{2x}\Rightarrow 3A=1\Rightarrow A=\dfrac{1}{3}$.",
                r"$y=C_1e^x+C_2e^{-x}+\dfrac{1}{3}e^{2x}$.",
            ],
            r'y=C_1e^x+C_2e^{-x}+\frac{1}{3}e^{2x}',
        )],
        tags=['PTVP cấp 2', 'không thuần nhất', 'nghiệm riêng', 'hệ số hằng', 'đặc trưng'],
    ),
    F(
        'bien-thien-hang-so', 'c6-ptvp', 'c6-cap-2',
        'Phương pháp biến thiên hằng số',
        r"y_p=-y_1\int\frac{y_2 f}{aW}\,dx+y_2\int\frac{y_1 f}{aW}\,dx,\qquad W=y_1y_2'-y_1'y_2",
        'Khi không đoán được nghiệm riêng, dùng hai nghiệm độc lập y₁, y₂ của phương trình thuần nhất và Wronskian W để tìm nghiệm riêng bằng tích phân.',
        symbols=[
            (r'y_1,\ y_2', 'hai nghiệm độc lập của phương trình thuần nhất'),
            (r'W', 'Wronskian: $W=y_1y_2\'-y_1\'y_2\ne 0$'),
            (r'f(x)', 'vế phải của phương trình dạng $y\'\'+py\'+qy=f$ (a = 1)'),
        ],
        conditions=[
            r"Phương trình đưa về dạng chuẩn $y''+p(x)y'+q(x)y=f(x)$ (hệ số $a=1$)",
            r'$W\ne 0$ trên khoảng xét',
        ],
        examples=[(
            r"Tìm nghiệm riêng của $y''+y=\dfrac{1}{\sin x}$ bằng biến thiên hằng số.",
            [
                r"Thuần nhất: $y_1=\cos x,\ y_2=\sin x$, $W=\cos^2x+\sin^2x=1$.",
                r"$y_p=-\cos x\int\sin x\cdot\dfrac{dx}{\sin x}+\sin x\int\cos x\cdot\dfrac{dx}{\sin x}$.",
                r"$=-\cos x\cdot x+\sin x\cdot\ln|\sin x|$.",
                r"$y_p=-x\cos x+\sin x\ln|\sin x|$.",
            ],
            r'-x\cos x+\sin x\ln|\sin x|',
        )],
        tags=['biến thiên hằng số', 'Wronskian', 'PTVP cấp 2', 'nghiệm riêng'],
    ),
    F(
        'ptvp-he-tuyen-tinh', 'c6-ptvp', 'c6-cap-2',
        'Hệ PTVP tuyến tính hệ số hằng (phương pháp trị riêng)',
        r"\begin{cases}x'=ax+by\\y'=cx+dy\end{cases}\ \Rightarrow\ \det(A-\lambda I)=0",
        'Hệ tuyến tính X′ = AX giải bằng cách tìm trị riêng λ và vector riêng v của ma trận A; nghiệm là tổ hợp các e^{λt}v.',
        symbols=[
            (r'A', r'ma trận hệ số $\begin{pmatrix}a&b\\c&d\end{pmatrix}$'),
            (r'\lambda,\ \vec{v}', 'trị riêng và vector riêng của A'),
        ],
        conditions=[
            r'Trị riêng thực phân biệt $\lambda_1\ne\lambda_2$: $X=C_1e^{\lambda_1 t}\vec{v}_1+C_2e^{\lambda_2 t}\vec{v}_2$',
            r'Trị riêng phức $\alpha\pm\beta i$: tách phần thực và phần ảo thành hai nghiệm thực độc lập',
        ],
        examples=[(
            r"Giải hệ $\begin{cases}x'=y\\y'=x\end{cases}$.",
            [
                r"$A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$; $\det(A-\lambda I)=\lambda^2-1=0\Rightarrow\lambda=\pm 1$.",
                r"$\lambda_1=1\Rightarrow\vec{v}_1=(1,1)$; $\lambda_2=-1\Rightarrow\vec{v}_2=(1,-1)$.",
                r"$x=C_1e^t+C_2e^{-t},\quad y=C_1e^t-C_2e^{-t}$.",
            ],
            r'x=C_1e^t+C_2e^{-t},\ y=C_1e^t-C_2e^{-t}',
        )],
        tags=['hệ PTVP', 'trị riêng', 'vector riêng', 'tuyến tính', 'hệ số hằng'],
    ),
    F(
        'ung-dung-ptvp-dao-dong', 'c6-ptvp', 'c6-ung-dung',
        'Ứng dụng: dao động điều hoà & tăng trưởng phân rã',
        r"y''+\omega^2 y=0\Rightarrow y=A\cos(\omega t+\varphi),\qquad \frac{dy}{dt}=ky\Rightarrow y=y_0e^{kt}",
        'Dao động điều hoà mô tả bằng phương trình vi phân bậc hai y″ + ω²y = 0 với nghiệm hình sin tần số ω. Quá trình tăng trưởng/phân rã theo thời gian tuân theo y′ = ky.',
        symbols=[
            (r'\omega', 'tần số góc riêng của dao động'),
            (r'A', 'biên độ dao động'),
            (r'\varphi', 'pha ban đầu'),
            (r'k', 'hằng số tốc độ tăng trưởng ($k>0$) hoặc phân rã ($k<0$)'),
        ],
        conditions=[
            r"Dao động điều hoà: $k=\omega^2>0$; hai hằng số $A,\varphi$ được xác định từ điều kiện đầu $y(0),\ y'(0)$",
            r'Tăng trưởng $k>0$, phân rã $k<0$; chu kỳ bán rã $T=\dfrac{\ln 2}{-k}$',
        ],
        examples=[(
            r"Một chất phóng xạ phân rã theo $N'= -kN$, chu kỳ bán rã $T=10$ ngày. Ban đầu có $100$ g. Tìm khối lượng sau $t$ ngày và số còn lại sau $30$ ngày.",
            [
                r"Nghiệm: $N(t)=N_0e^{-kt}$; $N_0=100$.",
                r"$N(T)=\dfrac{N_0}{2}\Rightarrow e^{-kT}=\dfrac{1}{2}\Rightarrow k=\dfrac{\ln 2}{10}$.",
                r"$N(30)=100\cdot 2^{-30/10}=100\cdot\dfrac{1}{8}=12{,}5$ g.",
            ],
            r'N(t)=100e^{-\frac{\ln 2}{10}t};\ N(30)=12{,}5\ \text{g}',
        )],
        tags=['ứng dụng', 'dao động', 'phân rã', 'tăng trưởng', 'PTVP', 'bán rã'],
    ),
]
