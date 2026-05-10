module complex(

    input a,
    input b,
    input c,
    input d,
    input e,
    input f,
    input g,
    input h,

    output y1,
    output y2

);

wire w1;
wire w2;
wire w3;
wire w4;
wire w5;
wire w6;
wire w7;
wire w8;

assign w1 = a & b;

assign w2 = c ^ d;

assign w3 = e | f;

assign w4 = w1 & w2;

assign w5 = w2 ^ w3;

assign w6 = w4 | g;

assign w7 = w5 & h;

assign w8 = w6 ^ w7;

assign y1 = w8 & w3;

assign y2 = w7 | w1;

endmodule