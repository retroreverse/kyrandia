; =============================================================================
; C0WGDLL.ASM -- Phar Lap 286|DOS-Extender DLL startup, Borland C++ 5 flavour,
;                as linked into the Worldgroup 3.00 / 3.12 DOS GALGSBL.DLL
;
; LLM PROVENANCE: clean-room reconstruction written in 2026 by an LLM
; (Anthropic Claude) from segments 1, 3 (first 6Ch bytes), 4 and 5 of the
; shipped WG 3.00 GALGSBL.DLL (11244c1c).  Not original Phar Lap or Borland
; source.  The object it stands in for is the "bc5\lib\c0phdll.obj" that
; Galacticomm's BC50-16.MAK names; no copy of it survives.  Its data segment
; and its init/exit table walkers are byte-identical to Borland C++ 5.01's
; Windows large-model DLL startup (C0DL.OBJ); the entry code is Phar Lap's.
; Unlike the Phar Lap 3.1 C0PHDLL.OBJ it has no reference to __exitbuf,
; __exitfopen or __exitopen, so the DLL imports nothing from WGSERVER for it.
; Labels and comments are the reconstructor's.
;
; Assemble: tasm /m2 c0wgdll.asm   (TASM 3.2)
; =============================================================================
        .286

_TEXT   segment byte public 'CODE'
_TEXT   ends
FARORDER segment word public 'FAR_DATA' ; LLM-RESTORED
FARORDER ends                   ; LLM-RESTORED
_DATA   segment word public 'DATA'
_DATA   ends
_INIT_  segment word public 'INITDATA'
InitStart label byte
_INIT_  ends
_INITEND_ segment byte public 'INITDATA'
InitEnd label byte
_INITEND_ ends
_EXIT_  segment word public 'EXITDATA'
ExitStart label byte
_EXIT_  ends
_EXITEND_ segment byte public 'EXITDATA'
ExitEnd label byte
_EXITEND_ ends
NULL    segment para public 'BEGDATA'
NULL    ends
_FPSEG  segment word public 'FPSEG'
_FPSEG  ends

DGROUP  group   _DATA,_INIT_,_INITEND_,_EXIT_,_EXITEND_

        extrn   DOSCREATEDSALIAS:far    ; PHAPI: data alias of a code selector

        public  LibEntry, __GetDGROUP, __terminate
        public  __cleanup, __restorezero
        public  _errno, __protected, __8086, __8087
        public  __version, __osversion, __osmajor, __osminor, __osmode
        public  __hInstance, __WinAllocFlag, __LockWIN87EM, __LockRTLHandle
        public  __abend, __csalias, __psp
        public  __FPVector, __acrtused
__acrtused equ  0

;------------------------------------------------------------------------------
; Data first: the code below then refers back to __csalias, so TASM emits
; its SEG fixups in place (a forward SEG would be emitted at the end of the
; LEDATA record and reorder the NE relocation records).
_DATA   segment
_errno          dw      0               ; 00h
__protected     dw      0               ; 02h
__8086          dw      0               ; 04h
__8087          dw      0               ; 06h
__version       label   word            ; 08h
__osversion     label   word
__osmajor       db      0
__osminor       db      0
__osmode        db      0               ; 0Ah
__hInstance     dw      0               ; 0Bh
__WinAllocFlag  dw      2000h           ; 0Dh
__LockWIN87EM   dw      1               ; 0Fh
__LockRTLHandle dw      0,0             ; 11h
                db      0,0             ; 15h
krnnam          db      'KERNEL',0      ; 17h
frlnam          db      'FREELIBRARY',0 ; 1Eh
__abend         dw      1               ; 2Ah
                dw      0,0,0,0,0,0     ; 2Ch
__csalias       dw      0               ; 38h  alias selector of _TEXT
__psp           dw      0               ; 3Ah
                dw      0,0             ; 3Ch
                db      'Borland C++ - Copyright 1995 Borland Intl.',0  ; 40h
_DATA   ends

NULL    segment
                db      0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
                db      0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
NULL    ends

_FPSEG  segment
__FPVector      dw      0,0
_FPSEG  ends


;------------------------------------------------------------------------------
_TEXT   segment
        assume  cs:_TEXT, ds:DGROUP

; LibEntry -- the DLL entry point Phar Lap calls when it loads the library.
; Gets a writable alias of this code segment, saves DGROUP in it for the exit
; walker, records the DOS version and PSP, and turns the third table walker
; (wlkdsa) from highest-priority-first into lowest-priority-first.
LibEntry proc   far
        push    ds
        push    bp
        push    si
        push    di
        mov     dx,DGROUP
        mov     ah,62h                  ; get PSP
        int     21h
        mov     es,bx
        mov     ds,bx
        push    cs
        push    seg __csalias
        push    offset DGROUP:__csalias
        call    DOSCREATEDSALIAS        ; (cs, &__csalias)
        or      ax,ax
        push    es
        mov     ax,seg __csalias
        mov     es,ax
        mov     es,word ptr es:__csalias
        mov     word ptr es:savdgr,DGROUP
        pop     es
        mov     ah,30h                  ; DOS version
        int     21h
        mov     bx,word ptr ds:[2Ch]    ; PSP: environment segment
        mov     ds,dx
        mov     word ptr __version,ax
        mov     word ptr __psp,es
        push    es
        mov     es,word ptr __csalias
        mov     byte ptr es:wlkcmp,72h  ; ja -> jb
        mov     byte ptr es:wlkdsa+1,0  ; mov ah,0FFh -> mov ah,0
        pop     es
        mov     ax,1
        pop     di
        pop     si
        pop     bp
        pop     ds
        retf
LibEntry endp

; __terminate -- run the exit procedures (#pragma exit) from WEP time.
__terminate proc far
        mov     ax,ds
        mov     es,ax
        push    si
        push    di
        mov     si,offset DGROUP:ExitStart
        mov     di,offset DGROUP:ExitEnd
        call    wlkesh
        pop     di
        pop     si
        retf
__terminate endp

__cleanup proc  far
        retf
__cleanup endp

__restorezero proc far
        retf
__restorezero endp

; _exit-style abort: [bp+4] = return code.
dllxit  proc    far
        mov     bp,sp
        mov     al,byte ptr [bp+4]
        mov     ah,4Ch
        int     21h
        retf
dllxit  endp

__GetDGROUP proc far
        mov     ax,DGROUP
        retf
__GetDGROUP endp

; Table walkers.  An entry is 6 bytes: +0 type (0 near, 1 far, 0FFh done),
; +1 priority, +2 near or far procedure.  SI = table start, DI = table end.
; wlkesl: ES:table, lowest priority first.
wlkesl  proc    near
wesl_nxt:
        mov     ax,100h
        mov     dx,di
        mov     bx,si
wesl_scn:
        cmp     bx,di
        je      wesl_fnd
        cmp     byte ptr es:[bx],0FFh
        je      wesl_skp
        mov     cl,byte ptr es:[bx+1]
        xor     ch,ch
        cmp     cx,ax
        jae     wesl_skp
        mov     ax,cx
        mov     dx,bx
wesl_skp:
        add     bx,6
        jmp     short wesl_scn
wesl_fnd:
        cmp     dx,di
        je      wesl_ret
        mov     bx,dx
        cmp     byte ptr es:[bx],0
        mov     byte ptr es:[bx],0FFh
        push    es
        je      wesl_near
        call    dword ptr es:[bx+2]
        pop     es
        jmp     short wesl_nxt
wesl_near:
        call    word ptr es:[bx+2]
        pop     es
        jmp     short wesl_nxt
wesl_ret:
        ret
wlkesl  endp

; wlkesh: ES:table, highest priority first.
wlkesh  proc    near
wesh_nxt:
        mov     ah,0
        mov     dx,di
        mov     bx,si
wesh_scn:
        cmp     bx,di
        je      wesh_fnd
        cmp     byte ptr es:[bx],0FFh
        je      wesh_skp
        cmp     byte ptr es:[bx+1],ah
        jb      wesh_skp
        mov     ah,byte ptr es:[bx+1]
        mov     dx,bx
wesh_skp:
        add     bx,6
        jmp     short wesh_scn
wesh_fnd:
        cmp     dx,di
        je      wesh_ret
        mov     bx,dx
        cmp     byte ptr es:[bx],0
        mov     byte ptr es:[bx],0FFh
        push    es
        je      wesh_near
        call    dword ptr es:[bx+2]
        pop     es
        jmp     short wesh_nxt
wesh_near:
        call    word ptr es:[bx+2]
        pop     es
        jmp     short wesh_nxt
wesh_ret:
        ret
wlkesh  endp

; wlkdsa: DS:table with DS restored from savdgr around each call.  As
; assembled it walks highest-first; LibEntry patches it to lowest-first.
wlkdsa  proc    near
wdsa_nxt:
        mov     ah,0FFh
        mov     dx,di
        mov     bx,si
wdsa_scn:
        cmp     bx,di
        je      wdsa_fnd
        cmp     byte ptr [bx],0FFh
        je      wdsa_skp
        cmp     byte ptr [bx+1],ah
wlkcmp  label   byte
        ja      wdsa_skp
        mov     ah,byte ptr [bx+1]
        mov     dx,bx
wdsa_skp:
        add     bx,6
        jmp     short wdsa_scn
wdsa_fnd:
        cmp     dx,di
        je      wdsa_ret
        mov     bx,dx
        push    ds
        pop     es
        push    es
        cmp     byte ptr [bx],0
        mov     byte ptr [bx],0FFh
        mov     ds,word ptr cs:savdgr
        je      wdsa_near
        call    dword ptr es:[bx+2]
        pop     ds
        jmp     short wdsa_nxt
wdsa_near:
        call    word ptr es:[bx+2]
        pop     ds
        jmp     short wdsa_nxt
wdsa_ret:
        ret
wlkdsa  endp

savdgr  dw      0                       ; DGROUP, stored by LibEntry
_TEXT   ends

        end     LibEntry
