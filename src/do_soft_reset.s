.syntax unified
.thumb

.global DoSoftReset
.type DoSoftReset, %function
DoSoftReset:
    push {r4, lr}
    ldr r1, =0x04000208
    movs r0, #0
    strh r0, [r1]
    bl m4aSoundVSyncOff
    bl ScanlineEffect_Stop
    @ Clear DMA enable/request bits for DMA1, DMA2 and DMA3.
    ldr r1, =0x040000BC
    ldr r3, =0x0000C5FF
    ldr r2, =0x00007FFF
    ldrh r4, [r1, #10]
    ands r4, r3
    strh r4, [r1, #10]
    ldrh r4, [r1, #10]
    ands r4, r2
    strh r4, [r1, #10]
    adds r1, #12
    ldrh r4, [r1, #10]
    ands r4, r3
    strh r4, [r1, #10]
    ldrh r4, [r1, #10]
    ands r4, r2
    strh r4, [r1, #10]
    ldr r0, =0x040000D4
    ldrh r1, [r0, #10]
    ands r1, r3
    strh r1, [r0, #10]
    ldrh r1, [r0, #10]
    ands r1, r2
    strh r1, [r0, #10]
    bl SiiRtcProtect
    movs r0, #0xFF
    bl SoftReset
    pop {r4}
    pop {r0}
    bx r0
.size DoSoftReset, . - DoSoftReset
