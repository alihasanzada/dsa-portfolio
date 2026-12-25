# İkili Axtarış Ağacı (BST)

Portfolionun qeyri-xətti struktur tələbi üçün əlavə edilmiş nümunə.
Hər düyündə bir tam ədəd açar saxlanılır; kiçik açarlar solda, böyük açarlar sağda yerləşir.
Təkrarlanan açar əlavə edilmir. Inorder traversal açarları artan sırada qaytarır.

| Əməliyyat | Ən yaxşı | Balanslı ağac | Ən pis |
|---|---|---|---|
| Əlavə etmə | Θ(1) | O(log n) | Θ(n) |
| Axtarış | Θ(1) | O(log n) | Θ(n) |
| Inorder | Θ(n) | Θ(n) | Θ(n) |

Ümumi yaddaş Θ(n), inorder üçün əlavə stek O(h), burada h ağacın hündürlüyüdür (nəticə siyahısı ayrıca Θ(n)).
Adi BST öz-özünə balanslaşmır; sıralı giriş onu xətti ağaca çevirə bilər.
AVL və ya Red-Black Tree böyük verilənlər üçün daha sabit seçimdir.

```bash
python3 bst.py
python3 -m unittest -v test_bst.py
```
