function validatePrompts(prompts) {
    return prompts.map((prompt, index) => ({
        id: index + 1,
        length: prompt.trim().length,
        isValid: prompt.trim().length >= 10
    }));
}

const samplePrompts = ["Explain binary search in C++", "Hi"];
console.log(validatePrompts(samplePrompts));
