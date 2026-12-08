func lengthOfLongestSubstring(s string) int {
	seen := make(map[byte]bool) // Input: s = "zxyzxyz"

	l := 0 // l r = 0
	maxLen := 0
	var r int

	for r = 0; r < len(s); r++ {
		// found dupe
		for seen[s[r]] {
			delete(seen, s[l])
			l += 1
		}

		// add new word as found
		seen[s[r]] = true

		// count max
		currentLen := r - l + 1
		if maxLen < currentLen {
			maxLen = currentLen
		}
	}
	return maxLen
}
