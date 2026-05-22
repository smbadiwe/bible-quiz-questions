#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

function convertJsonToMarkdown(jsonPath, mdPath) {
    if (!fs.existsSync(jsonPath)) {
        console.error(`Error: JSON file not found at '${jsonPath}'`);
        process.exit(1);
    }

    let data;
    try {
        const rawData = fs.readFileSync(jsonPath, 'utf8');
        data = JSON.parse(rawData);
    } catch (e) {
        console.error(`Error: Failed to read or parse JSON file.`, e.message);
        process.exit(1);
    }

    if (!Array.isArray(data)) {
        console.error("Error: JSON root must be a list of objects.");
        process.exit(1);
    }

    const markdownLines = [];
    markdownLines.push("# Questions and Answers\n");

    data.forEach((item, index) => {
        const itemIndex = index + 1;
        if (typeof item !== 'object' || item === null) {
            console.warn(`Warning: Skipping item at index ${itemIndex} because it is not an object.`);
            return;
        }

        const question = (item.q || '').trim();
        const answer = (item.a || '').trim();

        if (!question && !answer) {
            return;
        }

        markdownLines.push(`#### Q${itemIndex}: ${question}`);
        markdownLines.push(`${answer}\n`);
    });

    try {
        fs.writeFileSync(mdPath, markdownLines.join('\n'), 'utf8');
        console.log(`Successfully converted JSON to Markdown: '${mdPath}'`);
    } catch (e) {
        console.error(`Error writing Markdown file:`, e.message);
        process.exit(1);
    }
}

function main() {
    const args = process.argv.slice(2);
    if (args.length < 2) {
        console.log("Usage: node convert.js <input_json_file> <output_markdown_file>");
        process.exit(1);
    }

    const jsonPath = args[0];
    const mdPath = args[1];
    convertJsonToMarkdown(jsonPath, mdPath);
}

main();
