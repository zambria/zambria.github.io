#!/usr/bin/env node
/**
 * Fix HTML files: remove old btn-voltar CSS from inline <style> blocks
 * The btn-voltar CSS is now in style.css (top-right position, proper variables)
 */

const fs = require('fs');
const path = require('path');

const POSTS_DIR = path.join(__dirname, 'posts');
const OLD_BTN_VOLTAR_CSS = /\s*\.btn-voltar\s*\{[^}]*\}\s*/g;
const OLD_BTN_VOLTAR_HOVER = /\s*\.btn-voltar:hover\s*\{[^}]*\}\s*/g;
const OLD_BTN_VOLTAR_FOCUS = /\s*\.btn-voltar:focus\s*\{[^}]*\}\s*/g;

function fixHtmlFile(filepath) {
    let content = fs.readFileSync(filepath, 'utf8');
    let originalContent = content;
    
    // Remove old btn-voltar CSS rules from inline <style> block
    content = content.replace(OLD_BTN_VOLTAR_CSS, '');
    content = content.replace(OLD_BTN_VOLTAR_HOVER, '');
    content = content.replace(OLD_BTN_VOLTAR_FOCUS, '');
    
    // Clean up multiple blank lines
    content = content.replace(/\n{3,}/g, '\n\n');
    
    if (content !== originalContent) {
        fs.writeFileSync(filepath, content, 'utf8');
        return true;
    }
    return false;
}

function main() {
    const files = fs.readdirSync(POSTS_DIR)
        .filter(f => f.endsWith('.html') && f.startsWith('capitulo-'));
    
    console.log(`Encontrados ${files.length} arquivos HTML em posts/`);
    
    let fixed = 0;
    for (const file of files) {
        const filepath = path.join(POSTS_DIR, file);
        if (fixHtmlFile(filepath)) {
            console.log(`✅ Corrigido: ${file}`);
            fixed++;
        }
    }
    
    console.log(`\nTotal corrigidos: ${fixed}/${files.length}`);
    
    // Also fix index.html if it has the old CSS
    const indexPath = path.join(__dirname, 'index.html');
    if (fs.existsSync(indexPath)) {
        let content = fs.readFileSync(indexPath, 'utf8');
        let original = content;
        content = content.replace(OLD_BTN_VOLTAR_CSS, '');
        content = content.replace(OLD_BTN_VOLTAR_HOVER, '');
        content = content.replace(OLD_BTN_VOLTAR_FOCUS, '');
        if (content !== original) {
            fs.writeFileSync(indexPath, content, 'utf8');
            console.log('✅ Corrigido: index.html');
        }
    }
}

main();