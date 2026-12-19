" Basic settings
set number  " Display line numbers
set clipboard=unnamed " Yank to system clipboard
set sidescrolloff=8 " minimal number of screen columns either side of cursor if wrap is `false`
set scrolloff=4 " minimal number of screen lines to keep above and below the cursor
set cursorline " highlight the current line

" Indentation
set shiftwidth = 4
set tabstop = 4
set softtabstop = 4
set smartindent
set autoindent


" Search settings 
set incsearch " Search as you type 
set hlsearch " Set highlight on search
set ignorecase " Case-insensitive searching UNLESS \C or capital in search
set smartcase " Smart case
set iskeyword+=- " Treat - as part of the word when searching


" Have j and k navigate visual lines rather than logical ones
nmap j gj
nmap k gk

" I like using H and L for beginning/end of line
nmap H ^
nmap L $

" Quickly remove search highlights
nmap <F9> :nohl<CR>

" Y - Yank till end of line
nmap Y y$

" Center screen when jumping on find
"nmap n nzz   " This doesn't work in obsidian
"nmap N Nzz   " This doesn't work in obsidian

" Vertical scroll and center
" nmap <C-d> <C-d>zz  " For some reason doesn't work in obsidian
" nmap <C-u> <C-u>zz  " For some reason doesn't work in obsidian

" Press jk fast to exit insert mode
imap jk <Esc>
imap kj <Esc>

" Increment/decrement numbers
nmap + <C-a>
nmap - <C-x>

