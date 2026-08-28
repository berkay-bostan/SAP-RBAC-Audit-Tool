# SAP RBAC Audit Tool

SAP SuccessFactors gibi kurumsal HR sistemlerinde kullanıcı-rol-yetki 
yapısını analiz edip, güvenlik açısından riskli erişim örüntülerini 
otomatik olarak tespit eden bir Python aracı.

## Neden

Kurumsal sistemlerde zamanla şu tür riskler birikir:
- İşten ayrılan çalışanların hesapları/yetkileri kapatılmaz (orphaned accounts)
- Uzun süre kullanılmayan aktif erişimler (dormant access)
- Aynı kişide çakışması gereken yetkiler bulunur, örn. hem ödeme oluşturma 
  hem onaylama yetkisi (segregation of duties ihlali)
- Zamanla gereğinden fazla yetki biriken kullanıcılar (excessive privilege)

Bu tür riskler genelde elle, saatler süren Excel kontrolleriyle ya da hiç 
kontrol edilmiyor. Bu script, bu kontrolü saniyeler içinde, tekrar 
edilebilir şekilde yapıyor.

## Kontrol Edilen Kurallar

| Kural | Açıklama |
|---|---|
| Orphaned Account | Terminated kullanıcının hâlâ aktif rol ataması varsa |
| Dormant Access | 90+ gündür giriş yapmamış ama aktif erişimi olan kullanıcılar |
| Segregation of Duties | Payroll_Create ve Payroll_Approve rolüne aynı anda sahip kullanıcılar |
| Excessive Privilege | 5'ten fazla role sahip kullanıcılar |

## Kurulum ve Çalıştırma

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python3 src/audit.py
```

## Çıktı

Script, `output/risk_report.csv` dosyasına, her satırda bir kullanıcının 
hangi risk kategorisine düştüğünü gösteren birleşik bir rapor üretir.

## Kullanılan Veri

`data/` klasöründeki CSV dosyaları örnek/sahte veridir, gerçek bir 
kurumsal veri seti değildir. Proje yapısı, gerçek bir SAP SuccessFactors 
export'una veya API çıktısına uyacak şekilde tasarlanmıştır.

## Teknolojiler

- Python 3
- pandas
