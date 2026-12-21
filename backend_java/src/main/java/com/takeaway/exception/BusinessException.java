package com.takeaway.exception;

public class BusinessException extends RuntimeException {
    public final int status;

    public BusinessException(int status, String detail) {
        super(detail);
        this.status = status;
    }
}
