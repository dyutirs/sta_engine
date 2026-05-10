module complex(
    input a,
    input b,
    input c,
    input d,
    input e,
    output y
);

wire w1;
wire w2;
wire w3;

assign w1 = a & b;
assign w2 = c ^ d;
assign w3 = w1 | w2;
assign y = w3 & e;

endmodule