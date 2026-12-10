func isAnagram(s string, t string) bool {
	dict := make(map[byte]int)

	// kalau gak sama panjangnya
	if len(s) != len(t) {
		return false
	}

	// kalau sama panjang
	for x := 0 ; x < len(s) ; x ++ {
		dict[s[x]]++
		dict[t[x]]--
	}

	for _, eachLine := range dict {
		if eachLine != 0 {
			return false
		}
	}

	return true
}
