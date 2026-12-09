func characterReplacement(s string, k int) int {
	// Input -> s = "AAABABB", k = 1
	countWord := make(map[byte]int) // 1. Ubah string jadi byte
	l := 0
	maxAnswer := 0
	maxFreq := 0

	for r := 0; r < len(s); r++ {
		// Consecutive Seen
		countWord[s[r]] += 1
		if countWord[s[r]] > maxFreq {
			maxFreq = countWord[s[r]]
		}

		// Ukuran Window
		windowSize := r - l + 1

		if windowSize-maxFreq > k {
			countWord[s[l]]-- // 2. Ubah count jadi countWord
			l++
		}

		// Update jawaban maksimal
		if r-l+1 > maxAnswer {
			maxAnswer = r - l + 1
		}
	}

	return maxAnswer // 3. Tambah return
}
