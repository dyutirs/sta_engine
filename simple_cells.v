module AND_GATE(input A, input B, output Y);
    assign Y = A & B;
endmodule

module OR_GATE(input A, input B, output Y);
    assign Y = A | B;
endmodule

module NOT_GATE(input A, output Y);
    assign Y = ~A;
endmodule