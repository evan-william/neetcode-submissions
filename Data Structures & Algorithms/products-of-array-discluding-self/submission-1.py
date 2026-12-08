class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        panjang = len(nums)
        
        # Bikin array output sepanjang nums, isi dengan 1 semua dulu
        # Kalau nums = [1, 2, 4, 6], output awal = [1, 1, 1, 1]
        output = [1] * panjang
        
        # --- LANGKAH 1: PERKALIAN DARI KIRI (PREFIX) ---
        prefix = 1
        for i in range(panjang):
            # Taruh bekal dari kiri ke dalam output
            output[i] = prefix
            # Update bekal buat posisi selanjutnya
            prefix = prefix * nums[i]
            
        # --- LANGKAH 2: PERKALIAN DARI KANAN (POSTFIX) ---
        postfix = 1
        # Loop terbalik: dari index paling ujung belakang sampai 0
        # range(start, stop, step) -> stop di -1 supaya 0 ikut diproses
        for i in range(panjang - 1, -1, -1):
            # Kalikan output yang sudah ada (hasil dari kiri) dengan bekal dari kanan
            output[i] = output[i] * postfix
            # Update bekal buat posisi selanjutnya di sebelah kirinya
            postfix = postfix * nums[i]
            
        return output