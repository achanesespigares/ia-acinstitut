class Bloque(nn.Module):
    def __init__(s):
        super().__init__()
        s.norma1, s.norma2 = nn.LayerNorm(ANCHO), nn.LayerNorm(ANCHO)
        s.qkv, s.sale = nn.Linear(ANCHO, 3 * ANCHO), nn.Linear(ANCHO, ANCHO)
        s.sube, s.baja = nn.Linear(ANCHO, 4 * ANCHO), nn.Linear(4 * ANCHO, ANCHO)
        s.olvido = nn.Dropout(OLVIDO)

    def forward(s, x):
        b, n, _ = x.shape
        q, k, v = (z.view(b, n, CABEZAS, -1).transpose(1, 2) for z in s.qkv(s.norma1(x)).chunk(3, -1))
        mira = F.scaled_dot_product_attention(q, k, v, is_causal=True)          # cada letra mira a las de antes
        x = x + s.olvido(s.sale(mira.transpose(1, 2).reshape(b, n, ANCHO)))
        return x + s.olvido(s.baja(F.relu(s.sube(s.norma2(x)))))
